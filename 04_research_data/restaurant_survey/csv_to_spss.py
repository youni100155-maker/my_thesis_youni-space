#!/usr/bin/env python3
"""
餐廳滿意度調查 — SPSS (.sav) 變數架構檔產生器與 CSV/JSON 轉檔工具

使用方式：
1. 產生空白 SPSS 變數架構檔（內含完整中文變數標籤、值標籤與 NA 遺漏值設定）：
   python csv_to_spss.py --template

2. 將 Google 試算表匯出的 CSV 轉成 SPSS .sav 檔：
   python csv_to_spss.py restaurant_survey_raw.csv -o restaurant_survey_data.sav

3. 亦可將本機預覽模式下載的單筆 .json 備份轉成 .sav 測試：
   python csv_to_spss.py RS-20261224-xxxx.json -o preview_sample.sav
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd
import pyreadstat


NA_CODE = 99

COLUMN_ORDER: List[str] = [
    "server_received_at",
    "submission_id",
    "survey_code",
    "client_submitted_at",
    "duration_seconds",
    "sat_food",
    "sat_hygiene",
    "sat_service",
    "sat_price",
    "open_three_meals",
    "open_impressive_feature",
    "open_env_improvement",
]

LIKERT_COLS: List[str] = [
    "sat_food",
    "sat_hygiene",
    "sat_service",
    "sat_price",
]

TEXT_COLS: List[str] = [
    "server_received_at",
    "submission_id",
    "survey_code",
    "client_submitted_at",
    "open_three_meals",
    "open_impressive_feature",
    "open_env_improvement",
]

COLUMN_LABELS: Dict[str, str] = {
    "server_received_at": "伺服器收件時間 (Asia/Taipei)",
    "submission_id": "收執編號",
    "survey_code": "問卷代碼",
    "client_submitted_at": "前端送出時間 (ISO)",
    "duration_seconds": "填答耗時（秒）",
    "sat_food": "Q1. 餐廳的菜色是否令人滿意？",
    "sat_hygiene": "Q2. 餐廳的衛生環境是否令人滿意？",
    "sat_service": "Q3. 餐廳人員的服務態度是否令人滿意？",
    "sat_price": "Q4. 餐廳的價錢是否令人滿意？",
    "open_three_meals": "Q5. 一日3餐菜色評比（最好吃與最不符合口味）",
    "open_impressive_feature": "Q6. 餐廳令人印象深刻的特色",
    "open_env_improvement": "Q7. 餐廳環境可精進之處",
}

LIKERT_VALUE_LABELS: Dict[int, str] = {
    1: "非常不滿意",
    2: "不滿意",
    3: "普通",
    4: "滿意",
    5: "非常滿意",
    NA_CODE: "不清楚／不適用 (NA)",
}

VARIABLE_VALUE_LABELS: Dict[str, Dict[int, str]] = {
    col: dict(LIKERT_VALUE_LABELS) for col in LIKERT_COLS
}

MISSING_RANGES: Dict[str, List[int]] = {
    col: [NA_CODE] for col in LIKERT_COLS
}

VARIABLE_MEASURE: Dict[str, str] = {
    "server_received_at": "nominal",
    "submission_id": "nominal",
    "survey_code": "nominal",
    "client_submitted_at": "nominal",
    "duration_seconds": "scale",
    "sat_food": "ordinal",
    "sat_hygiene": "ordinal",
    "sat_service": "ordinal",
    "sat_price": "ordinal",
    "open_three_meals": "nominal",
    "open_impressive_feature": "nominal",
    "open_env_improvement": "nominal",
}

VARIABLE_DISPLAY_WIDTH: Dict[str, int] = {
    "server_received_at": 22,
    "submission_id": 24,
    "survey_code": 20,
    "client_submitted_at": 26,
    "duration_seconds": 12,
    "sat_food": 10,
    "sat_hygiene": 10,
    "sat_service": 10,
    "sat_price": 10,
    "open_three_meals": 40,
    "open_impressive_feature": 40,
    "open_env_improvement": 40,
}

VARIABLE_FORMAT: Dict[str, str] = {
    "duration_seconds": "F6.0",
    "sat_food": "F3.0",
    "sat_hygiene": "F3.0",
    "sat_service": "F3.0",
    "sat_price": "F3.0",
}


def encode_likert_value(val: object) -> float:
    if pd.isna(val):
        return np.nan
    text = str(val).strip()
    if text == "":
        return np.nan
    if text.upper() == "NA":
        return float(NA_CODE)
    try:
        return float(text)
    except ValueError:
        return np.nan


TEMPLATE_STRING_WIDTHS: Dict[str, int] = {
    "server_received_at": 32,
    "submission_id": 32,
    "survey_code": 32,
    "client_submitted_at": 32,
    "open_three_meals": 500,
    "open_impressive_feature": 500,
    "open_env_improvement": 500,
}


def build_template_dataframe() -> pd.DataFrame:
    """
    建立含 1 列空白佔位列之 DataFrame，使 SPSS 保留適當文字欄位寬度（A32 / A500），
    避免 0 列時 pyreadstat 將文字欄壓縮為 A1 而導致在 SPSS 內無法直接輸入中文。
    """
    data = {}
    for col in COLUMN_ORDER:
        if col in TEXT_COLS:
            width = TEMPLATE_STRING_WIDTHS.get(col, 64)
            data[col] = pd.Series([" " * width], dtype="object")
        else:
            data[col] = pd.Series([np.nan], dtype="float64")
    return pd.DataFrame(data, columns=COLUMN_ORDER)


def load_input_dataframe(input_path: Path) -> pd.DataFrame:
    suffix = input_path.suffix.lower()
    if suffix == ".json":
        raw = json.loads(input_path.read_text(encoding="utf-8"))
        rows = raw if isinstance(raw, list) else [raw]
        df = pd.DataFrame(rows)
    else:
        # keep_default_na=False ensures literal "NA" stays as string "NA" before explicit mapping to 99
        df = pd.read_csv(input_path, dtype=str, keep_default_na=False)

    out = pd.DataFrame()
    for col in COLUMN_ORDER:
        if col not in df.columns:
            if col in TEXT_COLS:
                out[col] = pd.Series([""] * len(df), dtype="object")
            else:
                out[col] = pd.Series([np.nan] * len(df), dtype="float64")
            continue

        if col in LIKERT_COLS:
            out[col] = df[col].map(encode_likert_value).astype("float64")
        elif col == "duration_seconds":
            out[col] = pd.to_numeric(df[col], errors="coerce").astype("float64")
        else:
            out[col] = df[col].fillna("").astype(str)

    return out


def export_sav(df: pd.DataFrame, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Ensure string columns have usable byte width in SPSS even for empty template
    variable_format = dict(VARIABLE_FORMAT)
    if len(df) == 0:
        variable_format.update(
            {
                "server_received_at": "A32",
                "submission_id": "A32",
                "survey_code": "A32",
                "client_submitted_at": "A32",
                "open_three_meals": "A500",
                "open_impressive_feature": "A500",
                "open_env_improvement": "A500",
            }
        )

    pyreadstat.write_sav(
        df,
        str(output_path),
        file_label="餐廳滿意度調查 (RESTAURANT_SAT_V1)",
        column_labels=COLUMN_LABELS,
        variable_value_labels=VARIABLE_VALUE_LABELS,
        missing_ranges=MISSING_RANGES,
        variable_measure=VARIABLE_MEASURE,
        variable_display_width=VARIABLE_DISPLAY_WIDTH,
        variable_format=variable_format,
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="產生餐廳滿意度調查 SPSS (.sav) 變數架構檔，或將 Google 試算表 CSV / JSON 轉換為 .sav"
    )
    parser.add_argument(
        "input_file",
        nargs="?",
        type=Path,
        help="輸入的 CSV（Google 試算表下載）或 JSON 備份檔路徑",
    )
    parser.add_argument(
        "--template",
        action="store_true",
        help="產生空白 SPSS 變數架構檔（0 筆資料，含完整中文標籤與遺漏值定義）",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="輸出的 .sav 檔案路徑",
    )
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent

    if args.template:
        out_path = args.output or (script_dir / "restaurant_survey_template.sav")
        df = build_template_dataframe()
        export_sav(df, out_path)
        print(f"[OK] 已產生 SPSS 空白變數架構檔：{out_path}（共 {len(COLUMN_ORDER)} 個變數）")
        return 0

    if not args.input_file:
        parser.error("請指定輸入 CSV/JSON 檔案，或加上 --template 產生空白 SPSS 變數架構檔。")

    if not args.input_file.exists():
        raise FileNotFoundError(f"找不到輸入檔案：{args.input_file}")

    out_path = args.output or args.input_file.with_suffix(".sav")
    df = load_input_dataframe(args.input_file)
    export_sav(df, out_path)
    print(f"[OK] 已轉換為 SPSS 檔案：{out_path}（共 {len(df)} 筆樣本、{len(COLUMN_ORDER)} 個變數）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
