# Visual Perception and Sensory Engagement in ASMR Videos: An Affective Computing Perspective

## Page 1

Received 27 November 2025, accepted 14 December 2025, date of publication 17 December 2025,
date of current version 24 December 2025.
Digital Object Identifier 10.1109/ACCESS.2025.3645704
Visual Perception and Sensory Engagement in
ASMR Videos: An Affective Computing
Perspective
SAHAR SEIFZADEH
1, EBRAHIM AZIZI
2, MAJID BEHZADPOUR
2,
KAI WU
2, (Senior Member, IEEE), AND BOŻENA KOSTEK
1, (Senior Member, IEEE)
1Multimedia Systems Department, Faculty of Electronics, Telecommunications and Informatics, Gdańsk University of Technology, 80-233 Gdańsk, Poland
2Department of Electrical and Computer Engineering, Texas Tech University, Lubbock, TX 79409, USA
Corresponding author: Bożena Kostek (bozena.kostek@pg.edu.pl)
The work of Kai Wu was supported by Texas Tech University through Higher Education Fund (HEF) New Faculty Startup,
Texas National Research University Fund (NRUF) Start Up, and the Core Research Support Fund.
ABSTRACT Autonomous Sensory Meridian Response (ASMR) is an audiovisual phenomenon charac-
terized by tingling sensations and deep relaxation triggered by whispering, tapping, facial expressions,
and hand gestures. While previous research has focused mainly on the acoustic features of ASMR, its
visual dimension remains critically understudied despite being central to the multisensory experience. This
paper presents the first comprehensive computational investigation of key visual triggers in ASMR videos.
To the best of our knowledge, no prior work has quantitatively analyzed visual features in ASMR; existing
studies address only auditory triggers or offer only qualitative commentary. Using a multimodal framework
that integrates temporal color variance, motion dynamics, and three-dimensional facial and hand landmark
modeling, we identify the visual components that differentiate highly engaging ASMR content from less
engaging material. Our results show that stable facial expressions and hand postures enhance social presence
and emotional comfort, while dynamic variations in motion and color reflect stylistic differences across
creators. These visual patterns shape viewer engagement in ways linked to both performer style and audience
psychological preferences. More broadly, our findings offer a quantitative foundation for optimizing the
visual design of ASMR and other calming audiovisual media used for relaxation and affective regulation.
INDEX TERMS Autonomous sensory meridian response (ASMR), ASMRtist, visual perceptual mecha-
nisms, audience engagement patterns.
I. INTRODUCTION
ASMR is a perceptual-emotional phenomenon characterized
by tingling sensations often felt along the scalp, neck, and
spine, triggered by auditory and visual stimuli such as whis-
pering, soft-spoken speech, tapping, crisp sounds, smiling,
hand movements, and intimate facial gestures. It is typically
associated with deep relaxation and emotional comfort [1],
[2]. This digital phenomenon has witnessed a substantial rise
in popularity, particularly through platforms like YouTube,
where creators, namely ASMRtists, produce ASMR content
with the explicit intention of inducing calming and pleasur-
The associate editor coordinating the review of this manuscript and
approving it for publication was Junchi Yan
.
able sensory experiences in viewers. ASMR’s popularity has
surged across online platforms. For example, the /r/ASMR
subreddit now hosts over 308,000 members [3], and YouTube
channels such as Gibi ASMR boast approximately 5.17 mil-
lion subscribers and 2.35 billion total views as of August
2025 [4], [5], illustrating the genre’s broad appeal and sus-
tained viewer engagement. Although scholarly research on
ASMR as a social phenomenon remains relatively limited,
academic interest in the subject has grown significantly in
recent years. A few studies have approached ASMR as a
form of digital culture, aiming to identify and define its
underlying social norms and boundaries. Several of these
investigations have drawn comparisons between ASMR and
other sensory-affective experiences such as synesthesia [6],
214108
 2025 The Authors. This work is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 License.
For more information, see https://creativecommons.org/licenses/by-nc-nd/4.0/
VOLUME 13, 2025

## Page 2

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
misophonia, and frisson, thereby situating ASMR within
a broader framework of atypical perceptual phenomena.
Moreover, some studies have highlighted ASMR’s potential
therapeutic benefits, linking it to enhanced mindfulness and
emotional regulation [1], [7], [8].
Recent neuroscience research has provided valuable
insights into how ASMR affects the brain and body. Brain
imaging studies have shown that ASMR triggers are linked
to increased activity in areas involved in emotional regu-
lation and reward, such as the nucleus accumbens, frontal
cortex, and insula [9]. Beyond brain activity, ASMR stim-
ulation is associated with decreased heart rate, pulse rate,
blood pressure, and respiratory rate, indicating relaxation
and parasympathetic activation. Some studies also report
increased skin conductance, heartbeat-evoked potentials, and
photoplethysmography [10], [11], [12].
ASMR involves coordinated auditory and visual stimula-
tion that activates discrete neural pathways. Auditory cues
are processed in the superior temporal gyrus (auditory cor-
tex) while visual stimuli are encoded in the primary visual
cortex (occipital lobe). Crucially, both modalities converge
in multisensory regions such as the posterior superior tem-
poral sulcus (pSTS) and insula, which support cross-modal
binding and affective experience [13]. This neural integration
is thought to underpin the tingling sensations and relax-
ation commonly reported during ASMR, and frames ongoing
research into the acoustical characteristics that drive its psy-
chophysiological effects [14]. In support of recent efforts to
explore acoustic patterns in whispered ASMR speech intro-
duced the ASMR-WS database, which includes over 10 hours
of multilingual whispered recordings in languages such as
English, French, and Japanese. Using Mel Frequency Cep-
stral Coefficient (MFCC) features and a Convolutional Neu-
ral Network-based classifier, their model achieved 90.83%
accuracy in unvoiced language identification. This publicly
available dataset provides a valuable resource for advancing
ASMR-related acoustic research. Also, in our recent study,
we analyzed common ASMR triggers such as whispering,
tapping, and scratching by comparing their acoustic features
using mel spectrograms. We applied similarity measures,
including Normalized Root Mean Squared Error (NRMSE),
Peak Signal-to-Noise Ratio (PSNR), and Structural Sim-
ilarity Index Measure (SSIM). This study also examined
whispering across languages such as Polish, Persian, Arabic,
and Turkish, highlighting the subjective nature of ASMR
responses despite measurable acoustic patterns [15]. Further
evidence indicates that smoothly structured, energy-dense
cyclic sound patterns are particularly effective at eliciting
ASMR responses. These acoustical features promote progres-
sive relaxation, with their impact remaining stable over time
and unaffected by spatial audio orientation [16], [17].
Although ASMR research has predominantly focused on
auditory triggers such as whispering, tapping, and binaural
stimulation, the visual dimension of ASMR content remains
critically understudied. This is surprising given that ASMR is
an inherently multisensory experience, where visual stimuli
such as facial expressions, direct eye contact, hand gestures,
and scene composition play a fundamental role in shaping
viewer engagement and emotional responses. Scientifically,
these visual components may influence parasympathetic ner-
vous system activity, attention, and emotional regulation,
core outcomes often associated with ASMR consumption.
However, a review of the literature reveals a lack of empirical
studies that quantify or systematically analyze the visual
features of ASMR videos using computational or behavioral
methods.
In contrast, similar methodologies have been widely
applied in adjacent fields, including affective computing,
film studies, and digital media analysis. For example,
Allaert et al. [18] evaluated a variety of optical flow tech-
niques for analyzing facial expressions, concluding that dense
flow methods can effectively capture subtle facial motion for
emotion classification. Such techniques are directly applica-
ble to ASMR, where facial micro-expressions and smooth
movements are central to viewer satisfaction but have yet
to be objectively studied. Mittal et al. [19] introduced the
Affect2MM framework, a multimodal deep learning model
trained to detect emotional causality in video content. They
demonstrate their method using clips from popular movies
like Titanic, sourced from datasets such as MovieGraphs
and LIRIS-ACCEDE. Their model integrated facial features,
motion, and scene-level context to infer emotional arcs across
multimedia content. This research highlights the poten-
tial of temporal visual modeling, which could be adapted
for ASMR to understand how slow, calming gestures and
gaze behavior contribute to relaxation over time. Moreover,
Udahemuka et al. [20] published a comprehensive review
on multimodal emotion recognition, which included visual,
vocal, and physiological data streams. They emphasized
that combining facial cues with contextual visual infor-
mation (e.g., lighting, background simplicity) significantly
enhances affective recognition accuracy. This finding under-
scores the importance of integrating scene composition and
facial analysis when evaluating ASMR’s visual effectiveness.
Additionally, Wang et al. [21] surveyed a wide range of
techniques used in video affective content analysis, includ-
ing color analysis, motion vectors, and visual rhythm. Their
review supports the idea that seemingly simple visual features
can strongly influence viewers’ affective responses, a princi-
ple directly applicable to the ASMR genre, where calming
visual rhythms and minimalist design elements are key to
viewer immersion.
Overall, these studies demonstrate both the scientific valid-
ity and technical feasibility of analyzing visual content for
emotional and sensory effects. Yet, no published research to
date has directly applied these methods to ASMR videos.
This represents a significant gap in the literature. How-
ever, no previous work has systematically examined which
visual characteristics specifically drive viewer engagement
in ASMR content. A systematic analysis of ASMR’s visual
VOLUME 13, 2025
214109

## Page 3

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
FIGURE 1. Schematic flowchart, (a) face and hand, (b) motion, and (c) color analysis pipelines.
dimensions could not only advance our understanding of
multisensory integration and emotion regulation but also help
define the key visual parameters that distinguish effective
ASMR content.
By integrating motion analysis, color variability track-
ing, and facial and hand expression modeling, we aim to
determine which visual features contribute to the popularity
and perceived attractiveness of ASMR content. Through a
systematic comparison of most-viewed versus least-viewed
videos on YouTube, this study seeks to uncover visual pat-
terns that enhance sensory engagement and viewer appeal.
These findings suggest that ASMR may engage the brain’s
natural relaxation and pleasure pathways. Additionally, some
studies have observed differences in brain connectivity pat-
terns among people who are more sensitive to ASMR. These
findings also have broader implications for affective com-
puting, human–computer interaction, and therapeutic media
design, as the identified visual patterns may support the
development of calming and emotionally attuned digital
systems.
Moreover, from an affective-computing perspective, the
visual features identified in our study correspond to estab-
lished computational markers of emotional experience.
Stable facial and hand postures contribute to perceived social
presence and low-arousal positive valence, while controlled
motion and color variation map onto predictors of calmness
used in valence–arousal models and multimodal emotion-
recognition frameworks. These findings suggest that the
proposed features can be incorporated into automated affect-
prediction systems, such as temporal affect regressors or
multimodal transformers, enabling continuous estimation of
viewer relaxation and engagement in ASMR contexts [22].
The extracted visual features may also support future mul-
timodal affect modeling. For example, temporally windowed
motion dynamics, facial–hand landmark patterns, scene-level
color statistics, and low-level audio descriptors could be used
as inputs to temporal affect regressors or multimodal trans-
former architectures designed to predict continuous affective
states such as valence, arousal, and engagement.
II. METHODOLOGY
We prepared a dataset of 84 videos, consisting of 42 most-
viewed and 42 least-viewed videos from the top ASM-
Rtists. Our analysis is divided into three main branches:
color, motion, and facial/hand analysis. After preprocessing,
we performed motion estimation and analyzed color variance.
214110
VOLUME 13, 2025

## Page 4

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
For the facial and hand data, we extracted key landmark
features, followed by clustering and classification. These
results were then postprocessed and further classified using
cluster labels. Finally, we mapped the significant clustered
and classified features back onto the original facial and hand
data to enable deeper, high-level analysis (Fig. 1).
A. DATA PREPARATION
In this study, we curated a dataset of ASMR videos from
six popular YouTube ASMRtists: Gentle Whispering, Gibi
ASMR, Matty Tingles, RaffyTaphy ASMR, ASMR Darling,
and Latte ASMR. The dataset includes four female and two
male creators. For each ASMRtist, we selected 14 videos,
seven with the most-viewed and seven with the least-viewed
counts, based on publicly available YouTube view metrics.
This created a balanced dataset of all videos.
To ensure comparability across video ratings, only mate-
rials published between 2018 and 2023 were included.
To maintain a stable and reliable dataset, we selected ASMR
creators with substantial long-term experience in producing
ASMR content on YouTube. The six ASMRtists included in
this study have between 9 and 14 years of continuous content
production, resulting in an average of approximately 10 years
of professional experience. This criterion ensured that the
dataset was derived from mature and consistently maintained
ASMR channels.
Furthermore, to standardize the temporal dimension for
analysis, all videos were trimmed to a uniform length of seven
minutes, corresponding to the shortest video in the dataset.
Importantly, the opening segment of ASMR videos plays a
critical role in determining viewer engagement, as the initial
minutes typically contain the core triggers, visual pacing,
and calming behaviors that influence whether viewers con-
tinue watching or disengage. The engagement levels in this
study were defined exclusively through publicly available
YouTube viewer statistics, specifically the number of video
views. View count was chosen because it is the most widely
used and reliable large-scale behavioral indicator of audience
engagement in digital media research. No physiological or
self-reported data were collected from viewers, as the aim of
this work was to analyze visual content features and relate
them to real-world popularity patterns. Accordingly, the
‘‘most-viewed’’ and ‘‘least-viewed’’ categories were deter-
mined solely based on substantial differences in view counts
for each ASMRtist.
B. MOTION ANALYSIS
To quantify the temporal dynamics of motion in ASMR
videos, we performed dense optical flow estimation across
the entire video frame sequence using the Farnebäck
algorithm, a polynomial-based two-frame method known
for its balance between accuracy and computational effi-
ciency [23] Unlike sparse optical flow, which tracks motion
at selected keypoints, dense flow computes per-pixel motion
vectors between consecutive grayscale frames, providing a
comprehensive representation of movement.
With all videos normalized to a length of seven minutes,
temporal consistency was primarily ensured by processing
every frame with subsampling, thereby preserving high tem-
poral resolution. Each pair of consecutive frames was first
converted to grayscale, then passed to the Farnebäck method
to obtain the horizontal and vertical motion components (flow
vectors) for every pixel. We then transformed these vectors
into polar coordinates, deriving both magnitude (intensity)
and direction of motion. For each frame, we calculated a
scalar motion rate by averaging the magnitudes of all flow
vectors across the frame. This resulted in a univariate time
series that reflects the overall intensity of motion across time.
To reduce the impact of camera jitter and global scene
motion, we applied a median filter across the temporal motion
signal. This helped isolate local movements more character-
istic of ASMR gestures (e.g., finger tapping, hand brushing),
allowing for a clearer distinction between subtle motion cues
and background motion. Finally, for each video, we calcu-
lated summary statistics of the motion rate (mean, standard
deviation, skewness, and kurtosis) to capture both the central
tendency and variability. These descriptors were then used
in statistical comparisons and group-level modeling to assess
motion-related differences across ASMR categories.
C. COLOR ANALYSIS
To characterize the temporal dynamics of color information
in ASMR videos, we conducted a frame-by-frame analy-
sis of color variance to capture moment-to-moment visual
complexity and stimulation. For computational efficiency,
we subsampled each video at a rate of one frame every
10 frames, which preserves temporal granularity while reduc-
ing redundancy. Each frame was initially converted to the
RGB color space to align with perceptual color interpretation.
We then computed the pixel-wise intensity variance for each
of the three-color channels across the spatial dimensions of
the frame. Although HSV color space provides perceptually
meaningful components, we intentionally chose RGB inten-
sity variance because it is known to be unstable under small
illumination changes, and saturation is sensitive to camera-
dependent white-balance variations, both of which introduce
noise in frame-by-frame analysis. In contrast, RGB intensi-
ties remain more stable across diverse lighting and device
conditions, which was essential for ensuring consistent mea-
surement across all videos.
To obtain a single scalar representation of color fluctuation
for each frame, we averaged the variance across channels.
This scalar was then used to construct a temporal profile of
color variance over the duration of the video. To summa-
rize these temporal fluctuations for each video, we extracted
four statistical descriptors: mean, standard deviation, skew-
ness, and kurtosis of the color variance time series. These
descriptors were then used for between-group comparisons
and regression analyses across ASMR categories.
This approach captures both the central tendency and the
distributional shape of visual variation, offering insights into
the stylistic and perceptual attributes of different ASMR
VOLUME 13, 2025
214111

## Page 5

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
categories. We used color variance to compare ASMR
categories, applying non-parametric statistical tests (e.g.,
Mann-Whitney U) and creating distribution plots and box-
plots to visualize between-group differences.
D. FACE AND HAND ANALYSIS
To balance efficiency with coverage, we extracted one frame
out of every 10 frames from each video. For each sam-
pled frame, face and hand detection were performed using
state-of-the-art deep learning models from the MediaPipe
framework. Specifically, face detection was carried out using
BlazeFace, a lightweight convolutional neural network opti-
mized for real-time face detection on mobile and edge
devices. The hand detection employed BlazePalm, a model
designed for robust palm localization, especially under chal-
lenging conditions such as occlusions, varying orientations,
or proximity to the camera.
Given the nature of ASMR content, where artists fre-
quently use hand gestures near the camera, including hand
detection alongside face detection, was essential. Hands not
only contribute to the sensory triggers in ASMR videos but
also frequently partially or fully occlude the face, necessitat-
ing joint modeling of both modalities for accurate expression
analysis. To reliably associate detected faces with the present-
ing artist, we selected the largest face in each frame, based
on the assumption that the main speaker occupies the most
prominent visual area. This heuristic is valid for almost all the
videos, as ASMR content typically features a single, front-
facing speaker. Following detection, we extracted detailed
spatial information using regression-based landmark estima-
tion models.
For facial analysis, we used the MediaPipe Face Mesh
model, which estimates 468 3D facial landmarks, enabling
fine-grained analysis of facial movements and expressions.
For hands, the MediaPipe Hand Landmark model was
employed to predict 21 3D hand landmarks (42 landmarks for
two hands), capturing finger and palm articulation. In addi-
tion to extracting landmark coordinates, we computed the
normalized mean and standard deviation of the detection
frequency for both faces and hands. This was defined as
the ratio of frames containing a valid detection to the total
number of analyzed frames in a video. This metric pro-
vides insight into average presence and variation of the
artist over time, and it is particularly useful in identifying
occlusions or segments where the face or hands are out of
frame.
Face and hand detection outputs were used to quantify
the presence of the artist in each video. For each video,
the normalized frequency of frames containing a detected
face or hand was calculated. The mean and standard devi-
ation of these frequencies were then computed for use in
subsequent comparisons between the most-viewed and least-
viewed video groups.
From the detected regions, 3D facial and hand landmarks
were extracted for all sampled frames. For each video,
landmark-wise mean values were computed to represent
reference postures, and landmark-wise standard deviation
values were computed to represent temporal variability in
expression.
The extracted data were organized into a dataset con-
taining 3,060 features: 468 facial landmarks and 42 hand
landmarks (from both hands), each represented by mean and
standard deviation across three coordinate dimensions. This
dataset was divided into two groups corresponding to the
most-viewed and least-viewed videos.
A statistical t-test was conducted on each feature to identify
differences between the two groups. Features identified as
significant were used as input for a dimensionality reduction
step using Principal Component Analysis (PCA), retaining
the first two components. These components served as the
feature space for clustering analysis.
Four clustering methods were evaluated: K-Means, Gaus-
sian Mixture Model (GMM), Spectral Clustering, and
Density-Based Spatial Clustering of Applications with Noise
(DBSCAN). DBSCAN parameters were adjusted by apply-
ing two constraints: first, each cluster must contain at least
80% of samples from a single class, and second, each
cluster must contain at least 5% of all samples from that
class.
The final set of significant features was spatially mapped
to corresponding facial and hand regions. This mapping pro-
vided the basis for later interpretation of expression-related
differences between groups.
III. RESULTS
A. COLOR VARIANCE
To evaluate the role of temporal visual dynamics in ASMR
video perception, we examined the distribution of frame-wise
color variance across all prominent ASMRtists, comparing
their most- and least-viewed videos. Fig. 2 shows the normal-
ized distributions of color variance plotted on a logarithmic
scale.
For four of the six ASMRtists, the most-viewed videos
consistently exhibited heavier tails in their distributions
compared to the least-viewed ones, indicating a larger pro-
portion of frames with higher variance values. This suggests
that these videos contained more frequent and pronounced
changes in visual properties over time. In contrast, the
least-viewed videos typically showed steeper drops in their
distributions, reflecting more uniform and visually stable
content.
Interestingly, the remaining two ASMRtists (Panels c and
d in Fig. 2) displayed the opposite trend: their least-viewed
videos contained higher proportions of large variance val-
ues. This divergence suggests that increased color variance
is not universally advantageous but may instead depend on
the stylistic choices or goals of the ASMRtist. For instance,
in some creators’ styles, elevated visual variability may
enhance engagement by providing dynamic and stimulating
visual input. In others, however, the same variability could
conflict with their established calming aesthetic, potentially
reducing effectiveness.
214112
VOLUME 13, 2025

## Page 6

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
FIGURE 2. Distribution of frame-wise color variance in different ASMRtists. The ASMRtists corresponding to
panels (a) through (f) are: (a) Latte, (b) Gibi, (c) Gentle, (d) Raffy, (e) Darling, and (f) Matty.
FIGURE 3. Histogram and Distribution of motion rate in different ASMRtists. The ASMRtists corresponding to: (a) Latte,
(b) Gibi, (c) Gentle, (d) Raffy, (e) Darling, and (f) Matty.
VOLUME 13, 2025
214113

## Page 7

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
FIGURE 4. The mean value and standard deviation of the artist’s presence
based on their face and hand detection through the most-viewed and the
least-viewed ASMR videos.
Importantly, across all ASMRtists, the differences between
the most- and least-viewed videos were statistically robust.
Results of the Mann–Whitney U test and T-test yielded p-
values<0.0001 in every case, confirming that the observed
differences in color variance distributions were highly
significant.
Taken together, these findings suggest that color variance
alone cannot fully explain viewer engagement across all
ASMRtists. Rather, its influence appears context-dependent,
serving as a distinguishing feature between most- and least-
viewed videos, but in directions that align with each creator’s
artistic intent and audience expectations.
B. MOTION RATE
To characterize the temporal structure and variability of
presenter movement in ASMR videos, we computed the
frame-level motion rate using dense optical flow, subse-
quently smoothed it with a moving average filter to capture
underlying trends while reducing frame-to-frame noise.
We applied a consistent subsampling rate of one frame per
10 across all videos to ensure comparability. For each ASM-
Rtist, we analyzed the most- and least-viewed videos and
compared their temporal motion dynamics.
Smoothed motion rates were plotted over time. As shown
in Fig. 3(c)&(e) (ASMRtists Gentle and Darling), the
least-viewed videos consistently demonstrated higher move-
ment levels and more frequent peaks, indicating less stillness
and potentially more visual distraction. This contrast was
reinforced by the accompanying density plots, where the
least-viewed videos had a higher mean motion rate com-
pared to the most-viewed counterparts. In the case of
Latte (Fig. 3(a)), motion trends between most-viewed and
least-viewed videos appeared more convergent over time,
though early-phase motion rates for least-viewed videos were
marginally higher. The density plots showed relatively over-
lapping distributions, though least-viewed videos still leaned
slightly toward higher motion rates on average. This indicates
a subtler motion-performance relationship in Latte’s videos.
For Gibi and Raffy (Fig. 3(b)&(d)), the pattern reversed:
the most-viewed videos showed sustained, high-amplitude
motion early in the timeline, followed by a gradual decline,
whereas the least-viewed videos remained relatively flat with
lower variability. The distribution curves visually confirmed
this, with most-viewed motion rates being more right-skewed
and peaking above the least-viewed densities. This sug-
gests that in Gibi’s case, increased motion may align more
closely with viewer preferences, possibly due to her energetic
style or content pacing. A similar trend can be observed in
Matty’s content (Fig. 3(f)), albeit with a slightly different
temporal pattern. The smoothed motion trajectories reveal
that least-viewed videos maintain relatively stable, lower-
amplitude movements throughout the video, with minimal
fluctuation over time. In contrast, most-viewed videos exhibit
more dynamic movement profiles—characterized by bursts
of elevated motion at multiple points along the timeline,
particularly in the first and final thirds. This trend is visually
apparent in the figure, where the most-viewed videos con-
sistently demonstrate higher motion values across the x-axis.
These findings reinforce the broader observation that higher
movement intensity is often associated with higher viewer
ratings, though this relationship may vary across ASMRtists.
C. FACE AND HAND PATTERNS
For face pattern detection, we followed a process that
involves confirming the face presence by counting the artist’s
face, extracting features through statistical analysis, reducing
dimensionality, clustering, modifying clusters with thresh-
olding, labeling clusters, classifying, scoring a face and hand
region, and finally creating a map of face and hand region
features.
The first aspect analyzed was the presence of the ASMR
artist within the video frames. Video frames were down-
sampled at a 1:10 ratio to reduce processing load. Face and
hand detection were then performed using the BlazeFace
and BlazePalm models from the MediaPipe framework in
Python. For frames containing multiple faces, a heuristic
was applied whereby the largest detected face was assumed
to correspond to the ASMR artist. The number of detected
artist faces was counted and normalized by the total number
of analyzed frames. Subsequently, the mean and standard
deviation of this normalized presence metric were computed
across both the most-viewed and least-viewed video groups.
It was observed that 83% of the sampled frames in the
most-viewed videos contained detectable faces, compared to
71% in the least-viewed videos. In both categories, around
30% of the frames included detectable hands. Results indicate
that the artist’s presence is more frequent and consistent in
the most-viewed videos compared to the least-viewed ones.
However, no significant differences were observed in hand
presence or stability between the two categories (Fig. 4).
1) SIGNIFICANT LANDMARK FEATURES
From the detected faces and hands in the video frames, 3D
facial landmarks were extracted using the MediaPipe Face
Mesh model. The dataset comprised all videos corresponding
to all ASMR artists, with the seven most-viewed and the
214114
VOLUME 13, 2025

## Page 8

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
FIGURE 5. Top 2 most significant landmark features (a) histogram,(b) violin distribution.
seven least-viewed videos selected per artist. Frame subsam-
pling was performed at a 1:10 ratio to reduce the dataset
size. Considering the high dimensionality, 468 facial and
42 hand landmarks per frame, each in three dimensions,
a latent representation of the landmark distributions was
constructed. This was achieved by computing the mean and
standard deviation for each landmark ID across all frames
within a given video. As a result, each video was represented
by 468 mean vectors and 468 standard deviation vectors
for the facial landmarks, and 42 mean vectors and 42 stan-
dard deviation vectors for the hand landmarks, all in three
dimensions. We refer to the concatenation of these statisti-
cal descriptors as the landmark feature, yielding a total of
3,060 landmark features per video. A statistical t-test was
performed to identify landmark features that exhibited statis-
tically significant differences between the most-viewed and
least-viewed videos. The significant features were primarily
associated with facial and hand landmarks predominantly
related to the standard deviation of the least-viewed videos,
with most variations occurring along the x-axis and some
along the z-axis. More accurately, all 468 standard deviations
of facial landmarks along the x direction, 23 at the z direc-
tion, and 13 standard deviations of hand landmarks along
the x direction, all from the least-viewed videos. We further
conducted a summary-level statistical analysis. Effect-size
analysis revealed that the median Cohen’s d was very small
(d = 0.015), and the mean effect size was similarly close to
zero (d = −0.070), indicating minimal group separation for
the majority of features. Half of all features (53.4%) demon-
strated only trivial effects (|d| < 0.2), while 31.0% exhibited
medium effects (0.2 ≤
|d|
< 0.5), and 15.6% showed
large effects (|d| ≥0.5). The observed effect sizes ranged
from −0.661 to 0.411, suggesting that although most fea-
tures conveyed limited discriminative information, a notable
subset displayed moderate to strong group differences. These
results indicate that, although some features are statistically
different, they mostly convey limited discriminative informa-
tion; therefore, further investigation is required to identify
features that provide meaningful and well-separated group
distinctions. Fig. 5 illustrates examples of these statistically
significant facial landmark features differentiating the two
video groups.
While the statistical test identifies individual landmark fea-
tures that exhibit statistically significant differences between
the most-viewed and least-viewed videos, it does not capture
the interrelationships among these features. Understanding
such relationships can provide insights into the coordinated
expression patterns between facial and hand movements.
To address this, clustering analysis was performed on the
reduced dimension built by the first two most significant
Principal Component (PC) values (PC1, PC2) using the
statistically significant landmark features. Among the clus-
tering methods evaluated, K-Means, GMM, Spectral Clus-
tering, and DBSCAN, the DBSCAN algorithm demonstrated
VOLUME 13, 2025
214115

## Page 9

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
FIGURE 6. Clustering of significant features in the PCA space (PC1 and
PC2). The tight upper left and small lower left clusters correspond to
facial features, whereas the dispersed cluster on the right represents
hand features. Results are shown for (a) K-means, (b)GMM, (c) spectral
clustering, and (d) DBSCAN.
superior performance. It effectively separated the features
into three distinct clusters: two corresponding to facial land-
mark features and one to hand landmark features, all labeled
as −1, 0, 1 (Fig. 6d). K-Means and GMM methods identified
five distinct clusters: three closely grouped facial clusters,
one more distinct facial cluster, and one hand cluster, all
labeled from 0-4 (Fig. 6a&b). Similarly, spectral clustering
also identified five clusters, comprising two pairs of closely
located facial clusters and one hand cluster, all labeled from
0-4 (Fig. 6c). When spatially adjacent clusters are merged,
the results from K-Means, GMM, and spectral clustering
demonstrate the same result as DBSCAN.
Furthermore, the silhouette score analysis reinforces the
superiority of DBSCAN over the other clustering approaches.
The GMM yielded a silhouette coefficient of approximately
0.36, indicating moderate cluster separation but noticeable
overlap among data points. K-Means produced a nearly iden-
tical score, indicating a similar limitation in capturing the
true data structure. Spectral Clustering performed less effec-
tively, with a silhouette score of about 0.23, suggesting weak
cohesion within clusters. In contrast, DBSCAN achieved
a markedly higher silhouette score of 0.84, demonstrating
substantially better-defined and well-separated clusters. This
substantial improvement highlights DBSCAN’s suitability
for our facial analysis, with statistically significant features
in the top 2 PCA component space.
The clustering analysis reveals that the most significant
facial landmark features exhibit low variance, predominantly
centered around zero and squeezed almost along the PC2 axis.
In contrast, the significant hand landmark features display
higher variance, particularly along the PC1 axis (Fig. 6).
These results indicate that the significant facial features
exhibit low variability, whereas significant hand landmarks
display high variability. In other words, the most-viewed
and the least-viewed videos are identifiable in terms
of large movements of hands but more gentle movements of
the artist’s face. Moreover, there should be consistency or
FIGURE 7. DBSCAN with fractional and purity threshold shows a
separation between face and hand landmark significant features,
classifiable with SVM.
harmony in the movements of some facial and hand
regions that we are to be extracted in the upcoming
sections.
The DBSCAN algorithm initially identified two facial
landmark clusters, one large and one small, while the
hand landmark cluster was clearly separated from the
facial clusters. To enhance cluster cohesion, two heuristic
post-processing steps were applied: a fractional threshold and
a purity threshold. These heuristics allowed for the exclu-
sion of smaller, less representative facial clusters, resulting
in a cleaner separation between significant facial and hand
landmark clusters. Using the cluster labels, a Support Vector
Machine (SVM) classifier is also applicable for classifying
the significant landmark features. The refined clustering out-
come is illustrated in Fig. 7.
2) MAPPING LOW-LEVEL SIGNIFICANT LANDMARK
FEATURES TO HIGHER-LEVEL FACIAL AND HAND
EXPRESSIONS
The distribution of low-level facial and hand features along
the first two principal components reveals clear consistency
and complete separation, suggesting substantial differences
between the most-viewed and least-viewed videos. These
differences are also stable in terms of feature variability.
Furthermore, facial and hand landmark features are distinctly
clustered, with significant facial landmarks exhibiting low
variability, while significant hand landmarks display high
variability. Despite these findings, the specific contributions
of individual facial and hand regions to this separation,
as well as the implications of their variability, remain unclear.
To address this, we mapped the significant landmark features
onto corresponding facial and hand regions and quantified
each region’s contribution, normalized to the total face and
hand significant landmarks. Figure 8 presents the five most
highly ranked regions for hand (Fig. 8a) and facial (Fig. 8b)
landmarks.
To provide a clearer representation of the contributions of
facial and hand regions relative to the overall set of regions,
the significant landmark features were mapped onto a neutral
background image of the artist’s face and hand (Fig. 9).
214116
VOLUME 13, 2025

## Page 10

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
FIGURE 8. Top 5 significant landmark features of (a) hands and (b)faces.
These background images serve purely for visualization pur-
poses, allowing for an intuitive interpretation of the spatial
distribution of the landmarks. Notably, the facial landmark
distribution exhibits asymmetries, which may be attributed
to variations in posture or movements during the recordings,
such as turning the head or interacting with objects, possibly
influenced by the predominance of right-handedness among
the artists. However, this hypothesis requires further investi-
gation for validation.
Analysis reveals that the most contributory facial regions
include cheeks, eyes, and lips. Interestingly, within the eye
region, the upper and lower eyelids exhibit a higher degree
of contribution compared to the eyeball itself. Although a
definitive statement regarding the role of eyelashes cannot
be made, they appear to contribute notably to the significant
features. Additionally, the corners of the lips, particularly
along the smile lines, have greater influence than the central
lip area (Fig. 9a). These findings suggest that facial regions
such as the cheeks, eyelids, eyelashes, smile lines, lip corners,
lips, jawline, and nose play a prominent role in the dynamics
of ASMR video content.
The analyzed features correspond to the mean and standard
deviation of facial and hand landmark positions in each video
frame, capturing both central tendency and variability of
these key points over time. High variability in these land-
marks reflects the extent to which different facial and hand
regions move relative to their average positions, and when
multiple landmarks exhibit similar patterns of variability,
this can be interpreted as motion harmony, a coordinated
movement suggesting that these features move together
in a synchronized manner. Our clustering analysis further
FIGURE 9. Mapping of the significant landmark features to the neutral
artist’s face (a) and hands (b).
supports this interpretation: landmarks with similar variabil-
ity were grouped into well-separated clusters, indicating con-
sistent co-movement within each cluster. This high-quality
clustering demonstrates that subsets of features exhibit coor-
dinated motion patterns, suggesting that motion harmony
between facial and hand movements may play an important
role in shaping viewer perception and, consequently, video
popularity.
Similarly, hand landmark analysis indicates a dominant
contribution from the fingers, particularly the index, middle,
and ring fingers, which appear to be more influential than
the thumb and little finger in shaping viewer engagement
(Fig. 9b).
It is important to clarify that although hand landmarks
exhibit larger variability than facial landmarks, this should
not be interpreted as the hand having a greater overall influ-
ence on feature separability or video content than the face.
Hand landmarks consist of 21 points in 3D space, whereas
facial landmarks consist of 468 points. Normalization, as well
as differences in landmark counts, can affect the observed
variance, particularly when visualized or analyzed in the
same PCA space. Our analyses, including both the deep
learning model and statistical evaluations, were performed
separately for hands and face, with clustering and classi-
fication conducted independently for each set of features.
Therefore, the current study cannot provide a direct com-
parison of the overall contributions of hands versus face,
nor can it assess their correlated effects. Investigating com-
bined or correlated contributions would require additional
methodological design. Nevertheless, the greater variability
of hand landmarks, supported by clustering analyses and
the large PC1 values (approximately 40–50), which indi-
cate high variance in the data and correspond to a larger
range of movements, reflects highly dynamic hand motion.
In contrast, facial features show much smaller PC1 and PC2
values and ranges (approximately −2.5 to 2.5), indicating
lower data variance, a more limited range of movements, and
more stable motion patterns. Overall, these results suggest
that hand movements play a substantial and dynamic role in
the ASMR experience.
VOLUME 13, 2025
214117

## Page 11

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
IV. DISCUSSION
This study aimed to identify visual-perceptual features that
differentiate high- and low-engagement ASMR videos by
analyzing a combination of low-level temporal features, per-
former dynamics, and spatial visual landmarks. Together,
these findings provide a multidimensional understanding of
how subtle visual cues contribute to affective resonance, psy-
chological comfort, and viewer engagement in ASMR media.
One of the key findings came from the analysis of temporal
color variance. Across various ASMRtists, videos with higher
engagement exhibited more dynamic and varied color tran-
sitions. These results align with previous research in visual
aesthetics and affective media, which has shown that temporal
variability in color and luminance can enhance attention and
emotional response [24]. In ASMR, where the goal is calm-
ness rather than arousal, gentle visual stimulation through
moderate color variation can increase immersion without
overwhelming the viewer. Individual differences, including
sensory sensitivity to lighting or color, and, in some cases,
mild aversive reactions to specific hues, may also explain
why some viewers prefer low-motion, low-variability ASMR
visuals, while others respond more strongly to dynamic hand
movements.
Motion analysis also showed that movement patterns play
a significant role in viewer perception. Most highly rated
videos had smoother and less erratic motion, supporting prior
findings that low-intensity and rhythmically timed motion
fosters attentional focus and parasympathetic activation [25],
[26]. Temporal color variance and motion dynamics were
analyzed as independent visual modalities. Color variance
captured frame-level intensity fluctuations across the RGB
channels, whereas motion dynamics quantified temporal
movement patterns using dense optical flow. These features
were not fused with facial and hand landmarks but were used
as complementary indicators of temporal visual behavior.
Observing fine-grained hand actions may enhance engage-
ment through embodied-cognition mechanisms, as such
movements can evoke vicarious tactile sensations and fos-
ter tactile imagination. This offers a theoretical explanation
for why higher hand-movement variance in the most-viewed
videos may lead to increased viewer engagement [27], [28].
Some ASMRtists, such as Gibi and Raffy, demonstrated
the opposite trend, where structured, dynamic motion posi-
tively contributed to engagement. One possible explanation
is that their audience may have higher levels of openness to
experience, a personality trait linked to curiosity, a prefer-
ence for novelty, and richer sensory input, which has been
shown to influence the enjoyment of complex aesthetic expe-
riences [29], [30]. Conversely, for some ASMRtists, such as
Gentle and Darling, with lower overall motion rates, their
audiences may prefer the sense of safety, predictability, and
low arousal that pacing affords, preferences associated with
higher neuroticism or lower openness, where stable and pre-
dictable sensory input is perceived as more relaxing and
trustworthy [31], [32].
Beyond motion intensity, the temporal structure of pre-
senter movement captured through optical flow and density
plots highlighted the importance of timing and fluctuation.
Top-rated videos showed motion that was not only lower
in overall intensity but also better modulated over time.
This suggests that rhythmicity and predictability in visual
dynamics can be more soothing and engaging compared to
erratic peaks and fluctuations in less engaging content [33].
Additionally, analysis of the artist’s visual presence revealed
that face frequency was significantly higher in the most-
viewed videos. This supports theories of social presence
and parasocial interaction, where consistent visual contact
with a human face fosters emotional engagement and per-
ceived intimacy [34], [35]. Repeated visual exposure to facial
expressions, especially those conveying calmness, attentive-
ness, or friendliness, likely acts as a stabilizing social cue,
reinforcing affective mirroring and viewer comfort. In con-
trast, hand presence showed no significant differences across
categories, suggesting that hand gestures may function more
as episodic sensory triggers rather than continuous social
signals [36].
Facial and hand landmark analysis provided further
insights. Highly rated videos exhibited lower facial landmark
variability, particularly along the x (horizontal) and z (depth)
axes, suggesting that expressive consistency contributes pos-
itively to viewer perception. Erratic or unpredictable facial
movements, by contrast, may disrupt emotional synchrony or
create dissonance, thereby detracting from ASMR’s calming
qualities [37]. Interestingly, hand landmark variability was
higher in the most engaging videos, particularly in the index,
middle, and ring fingers, which are often involved in popu-
lar ASMR triggers like tapping or tracing. This aligns with
embodied cognition frameworks, in which manual activity
contributes to tactile imagination and sensory grounding [38].
Rather than signaling emotional intent, hand gestures may
simulate physical interaction, enhancing the viewer’s sense
of presence and embodiment. Dimensionality reduction and
clustering of landmark features revealed distinct patterns:
facial landmarks formed tight, low-variance clusters, while
hand landmarks formed separate, higher-variance clusters.
This suggests two complementary visual systems: facial
stillness supports emotional stability and social resonance,
while hand motion provides dynamic sensory input. Together,
they create an effective choreography that underlies effective
ASMR content.
Mapping these landmarks onto neutral visual templates
showed that cheeks, eyelids, smile lines, and lip corners
were the most influential facial regions, while central fin-
gers dominated hand contributions [38]. Facial asymmetry,
possibly due to right-handed gestures, may influence affec-
tive interpretation and perceived authenticity [39], though
further study is needed. Overall, the psychological effec-
tiveness of ASMR videos appears to depend on integrating
visual stability and variation: consistent facial presence and
microexpressions provide a soothing social-emotional frame-
214118
VOLUME 13, 2025

## Page 12

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
work, while variable hand gestures deliver dynamic sensory
input, which aligns with the latest study [40]. When rhythmi-
cally aligned and stylistically coherent, these elements foster
immersion, entrainment, and affective regulation. While this
study did not directly assess anxiety or clinical outcomes,
identifying visual features that distinguish highly engag-
ing ASMR videos provides valuable empirical insights for
content creators. These findings offer a data-driven basis
for optimizing ASMR video production by highlighting key
perceptual elements associated with viewer engagement.
This study involves a limited number of ASMR creators’
videos, which may restrict the generalizability despite our
efforts to include videos from different styles. Engagement
was measured using view counts, an indirect metric, and
future research could incorporate subjective or physiological
measures. Lastly, the analysis focused solely on visual fea-
tures and did not consider audio or audio–visual synchrony.
It should be noted that, when applying these computational
insights to ASMR content creation, ethical and creative con-
siderations should be respected, including preserving artist
authenticity and avoiding visually overstimulating or manip-
ulative design choices.
V. CONCLUSION
This study developed a multimodal computational framework
to identify the visual features most strongly associated with
audience engagement in ASMR videos on YouTube. Analysis
of the most-viewed and least-viewed videos from promi-
nent ASMRtists demonstrated that engagement results from
the coordinated interaction of multiple perceptual elements.
Stable facial expressions with minimal variation and subtle
microexpressions enhanced emotional resonance and social
presence, while dynamic, high-variance hand movements
provided rich sensory stimulation and strengthened embodied
engagement. Greater temporal color variability, characterized
by broader distributions and higher mean variance, distin-
guished the most engaging content, while differences in
motion rates reflected varying audience preferences, rang-
ing from a desire for novelty to a preference for comfort.
The personal characteristics of both the ASMRtist and their
audience were also found to be important in shaping engage-
ment, indicating that performer style and audience disposition
should be considered alongside visual features. These find-
ings emphasize the importance of aligning facial stability,
gesture variability, color dynamics, and motion intensity with
specific aesthetic and emotional expectations. This work
advances the scientific understanding of affective visual com-
munication and provides a quantitative basis for optimizing
ASMR and related affective media in applications such as
virtual reality, telepresence, and digital therapeutics.
Future research could expand on this work by combin-
ing acoustic features with visual dynamics to better capture
the multisensory nature of ASMR engagement. Specifically,
examining how the timing synchronization between microex-
pressions, hand gestures, and auditory triggers, such as
whispering or tapping, influences immersion may help clarify
the mechanisms underlying embodied resonance. Creating
multimodal models that integrate spectral and timbral sound
features with motion and color changes in videos could also
improve predictions of audience engagement. Additionally,
pairing these analyses with physiological measurements of
relaxation or tingling responses would enable researchers to
go beyond viewership metrics and offer a deeper understand-
ing of how specific audio-visual combinations influence sen-
sory and emotional states. Lastly, cross-cultural studies and
adaptive systems that tailor multimodal cues could reveal how
universal versus individual factors shape ASMR experiences
across different audiences. The next study could include
classifying specific hand-movement types (e.g., tapping,
brushing, rotational gestures) to investigate whether different
gesture categories contribute differentially to engagement and
whether their variability corresponds with embodied cogni-
tion mechanisms, such as tactile imagination and vicarious
tactile simulation.
Also, future work could benefit from more advanced
techniques for fine-grained hand-movement analysis. Recent
research in human–machine interaction and intelligent reha-
bilitation has introduced 3D deep learning models for
hand-surface segmentation and motion tracking using point
cloud data. While these methods were developed for clini-
cal and interactive applications, their underlying principles,
precise 3D hand modeling, robust segmentation, and detailed
motion representation, could be adapted to analyze subtle
hand gestures in ASMR content automatically. Incorporating
such techniques represents a promising future direction for
our work [41], [42].
CONFLICT OF INTEREST
The authors declare that they have no conflict of interest.
AUTHOR CONTRIBUTION
Sahar Seifzadeh, Kai Wu, and Bożena Kostek conceived the
study. Ebrahim Azizi conducted the face and hand analyses,
performed computations, and drafted the related result dis-
cussions. Majid Behzadpour conducted the motion and color
analyses, performed computations, and drafted the related
result discussions. Sahar Seifzadeh prepared the dataset and
led the writing and interpretation of the findings. Kai Wu and
Bożena Kostek critically revised the manuscript.
ETHICAL CONSIDERATION
The authors declare that they have no financial or personal
relationships that could have inappropriately influenced the
content of this article.
REFERENCES
[1] G. L. Poerio, E. Blakey, T. J. Hostler, and T. Veltri, ‘‘More than a feel-
ing: Autonomous sensory meridian response (ASMR) is characterized by
reliable changes in affect and physiology,’’ PLoS ONE, vol. 13, no. 6,
Jun. 2018, Art. no. e0196645, doi: 10.1371/journal.pone.0196645.
[2] H. J. Engelbregt, K. Brinkman, C. C. E. van Geest, M. Irrmischer,
and J. B. Deijen, ‘‘The effects of autonomous sensory meridian response
(ASMR) on mood, attention, heart rate, skin conductance and EEG in
healthy young adults,’’ Exp. Brain Res., vol. 240, no. 6, pp. 1727–1742,
Jun. 2022, doi: 10.1007/s00221-022-06377-9.
VOLUME 13, 2025
214119

## Page 13

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
[3] Cherrytwizzlers. [Discussion] ASMR Has Been Diluted Into Mass
Produced Slop. Accessed: Aug. 8, 2025. [Online]. Available: https://www.
reddit.com/r/asmr/comments/1m83act/discussion_asmr_has_been_dilute
d_into_mass/
[4] YouTube. Gibi ASMR. Accessed: Aug. 8, 2025. [Online]. Available:
https://www.youtube.com/channel/UCE6acMV3m35znLcf0JGNn7Q
[5] Social Blade. Gibi ASMR’s YouTube Statistics. Accessed: Aug. 8, 2025.
[Online]. Available: https://socialblade.com/youtube/handle/gibiasmr
[6] G. L. Poerio, M. Ueda, and H. M. Kondo, ‘‘Similar but different:
High prevalence of synesthesia in autonomous sensory meridian
response
(ASMR),’’
Frontiers
Psychol.,
vol.
13,
Sep.
2022,
Art. no. 990565.
[7] N. Sakurai, K. Nagasaka, K. Sasaki, Y. Yuguchi, S. Takahashi, S. Kasai,
H. Onishi, and N. Kodama, ‘‘The relaxation effect of autonomous sensory
meridian response depends on personal preference,’’ Frontiers Human
Neurosci., vol. 17, Dec. 2023, Art. no. 1249176.
[8] B. K. Fredborg, J. M. Clark, and S. D. Smith, ‘‘Mindfulness and
autonomous sensory meridian response (ASMR),’’ PeerJ, vol. 6, p. e5414,
Aug. 2018.
[9] T. Lohaus, S. C. Schreckenberg, S. Bellingrath, and P. Thoma,
‘‘Autonomous
sensory
meridian
response
(ASMR):
A
PRISMA-
guided systematic review,’’ Psychol. Consciousness, Theory, Res.,
Pract., vol. 12, no. 4, pp. 594–648, Dec. 2025. [Online]. Available:
https://psycnet.apa.org/record/2024-23215-001
[10] B. C. Lochte, S. A. Guillory, C. A. H. Richard, and W. M. Kelley, ‘‘An fMRI
investigation of the neural correlates underlying the autonomous sensory
meridian response (ASMR),’’ BioImpacts, vol. 8, no. 4, pp. 295–304,
Sep. 2018.
[11] S. Seifzadeh and B. Kostek, ‘‘Exploring the technological dimension of
autonomous sensory meridian response-induced physiological responses,’’
PeerJ, vol. 12, Jul. 2024, Art. no. e17754.
[12] Y. Kim, A. Cho, H. Lee, and M. Whang, ‘‘Impact of sound and image
features in ASMR on emotional and physiological responses,’’ Appl. Sci.,
vol. 14, no. 22, p. 10223, Nov. 2024.
[13] S. Seifzadeh, V. Asayesh, M. T. Nikjeh, M. Dehghani, E. R. Parsa,
and F. Asgharianasl, ‘‘The physiological effects of ASMR on anxiety,’’
Frontiers Biomed. Technol., vol. 10, no. 4, pp. 459–464, Sep. 2023,
doi: 10.18502/fbt.v10i4.13728. [Online]. Available: https://publish.kne-
publishing.com/index.php/fbt/article/view/13728
[14] T. Noesselt, D. Bergmann, H.-J. Heinze, T. Münte, and C. Spence,
‘‘Coding of multisensory temporal patterns in human superior temporal
sulcus,’’ Frontiers Integrative Neurosci., vol. 6, p. 64, Aug. 2012, doi:
10.3389/fnint.2012.00064.
[15] M. Song, Z. Yang, E. Parada-Cabaleiro, X. Jing, Y. Yamamoto, and
B. Schuller, ‘‘Identifying languages in a novel dataset: ASMR-
whispered speech,’’ Frontiers Neurosci., vol. 17, Jun. 2023, Art. no.
1120311.
[16] T. Piernicki, S. Seifzadeh, and B. Kostek, ‘‘Decoding soundscape stimuli
and their impact on ASMR studies,’’ Int. J. Electron. Telecommun., vol. 70,
no. 4, pp. 815–822, Nov. 2024.
[17] Z. Fang, B. Han, H. H. Sveen, C. C. Cao, and H. D. Schotten, ‘‘How
cyclic acoustic patterns influence ASMR perception: A signal processing
perspective,’’ 2025, arXiv:2504.00621.
[18] B. Allaert, I. R. Ward, I. M. Bilasco, C. Djeraba, and M. Bennamoun,
‘‘Optical flow techniques for facial expression analysis—A practical eval-
uation study,’’ Neurocomputing, vol. 500, pp. 434–448, Aug. 2022, doi:
10.1016/j.neucom.2022.05.077.
[19] T. Mittal, P. Mathur, A. Bera, and D. Manocha, ‘‘Affect2MM: Affective
analysis of multimedia content using emotion causality,’’ in Proc.
IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), Jun. 2021,
pp. 5657–5667. [Online]. Available: http://openaccess.thecvf.com/content/
CVPR2021/html/Mittal_Affect2MM_Affective_Analysis_of_Multimedia
_Content_Using_Emotion_Causality_CVPR_2021_paper.html
[20] G. Udahemuka, K. Djouani, and A. M. Kurien, ‘‘Multimodal emotion
recognition using visual, vocal and physiological signals: A review,’’ Appl.
Sci., vol. 14, no. 17, p. 8071, Sep. 2024.
[21] S. Wang and Q. Ji, ‘‘Video affective content analysis: A survey of state-of-
the-art methods,’’ IEEE Trans. Affect. Comput., vol. 6, no. 4, pp. 410–430,
Oct. 2015.
[22] F. Noroozi, C. A. Corneanu, D. Kaminska, T. Sapinski, S. Escalera, and
G. Anbarjafari, ‘‘Survey on emotional body gesture recognition,’’ IEEE
Trans. Affect. Comput., vol. 12, no. 2, pp. 505–523, Apr. 2021, doi:
10.1109/TAFFC.2018.2874986.
[23] D. Welke and E. A. Vessel, ‘‘Examining the effects of free gaze and
dynamic video stimuli on engagement, eye movements, and EEG signal
quality in a visual aesthetic rating task,’’ bioRxiv, vol. 2019, pp. 1–9,
Mar. 2019.
[24] C. Wöllner, D. Hammerschmidt, and H. Albrecht, ‘‘Slow motion in films
and video clips: Music influences perceived duration and emotion, auto-
nomic physiological activation and pupillary responses,’’ PLoS ONE,
vol. 13, no. 6, Jun. 2018, Art. no. e0199161.
[25] K. J. Koruth, A. Lang, R. F. Potter, and R. L. Bailey, ‘‘A com-
parative analysis of dynamic and static indicators of parasympathetic
and sympathetic nervous system activation during TV viewing,’’ Com-
mun. Methods Measures, vol. 9, nos. 1–2, pp. 78–100, Jan. 2015, doi:
10.1080/19312458.2014.999752.
[26] V. Gazzola and C. Keysers, ‘‘The observation and execution of actions
share motor and somatosensory voxels in all tested subjects: Single-subject
analyses of unsmoothed fMRI data,’’ Cerebral Cortex, vol. 19, no. 6,
pp. 1239–1255, Jun. 2009, doi: 10.1093/cercor/bhn181.
[27] C. Keysers, J. H. Kaas, and V. Gazzola, ‘‘Somatosensation in social per-
ception,’’ Nature Rev. Neurosci., vol. 11, no. 6, pp. 417–428, Jun. 2010.
[28] M. R. Leary and R. H. Hoyle, Handbook of Individual Differences in Social
Behavior. London, U.K.: Guilford Press, 2009.
[29] P. J. Silvia and E. C. Nusbaum, ‘‘On personality and piloerection:
Individual differences in aesthetic chills and other unusual aesthetic expe-
riences,’’ Psychol. Aesthetics, Creativity, Arts, vol. 5, no. 3, pp. 208–214,
Aug. 2011.
[30] M. Jokela, W. Bleidorn, M. E. Lamb, S. D. Gosling, and P. J. Rentfrow,
‘‘Geographically varying associations between personality and life sat-
isfaction in the London metropolitan area,’’ Proc. Nat. Acad. Sci. USA,
vol. 112, no. 3, pp. 725–730, Jan. 2015, doi: 10.1073/pnas.1415800112.
[31] C. Rieck, P. Penava, and R. Buettner, ‘‘A systematic literature review of
machine learning-based personality trait detection using electroencephalo-
graphic data,’’ IEEE Access, vol. 13, pp. 114812–114833, 2025.
[32] J. London, B. Burger, M. Thompson, and P. Toiviainen, ‘‘Speed on the
dance floor: Auditory and visual cues for musical tempo,’’ Acta Psycho-
logica, vol. 164, pp. 70–80, Feb. 2016.
[33] F. Biocca, C. Harms, and J. K. Burgoon, ‘‘Toward a more robust theory
and measure of social presence: Review and suggested criteria,’’ Presence,
vol. 12, no. 5, pp. 456–480, Oct. 2003.
[34] Parasocial Interaction: A Review of the Literature and a Model for Future
Research: Media Psychology. Accessed: Aug. 8, 2025. [Online]. Available:
https://www.tandfonline.com/doi/abs/10.1207/S1532785XMEP0403_04
[35] V. Schwind, P. Knierim, C. Tasci, P. Franczak, N. Haas, and N. Henze,
‘‘‘These are not my hands!’: Effect of gender on the perception of avatar
hands in virtual reality,’’ in Proc. CHI Conf. Human Factors Comput. Syst.,
May 2017, pp. 1577–1582.
[36] R. E. Jack, O. G. B. Garrod, and P. G. Schyns, ‘‘Dynamic facial expressions
of emotion transmit an evolving hierarchy of signals over time,’’ Current
Biol., vol. 24, no. 2, pp. 187–192, Jan. 2014.
[37] A.
Orce-Romero,
A.
Iglesias-Linares,
M.
Cantillo-Galindo,
R. M. Yañez-Vico, A. Mendoza-Mendoza, and E. Solano-Reina, ‘‘Do
the smiles of the world’s most influential individuals have common
parameters?’’ J. Oral Rehabil., vol. 40, no. 3, pp. 159–170, Mar. 2013,
doi: 10.1111/joor.12027.
[38] W. R. Powell and J. A. Schirillo, ‘‘Asymmetrical facial expressions in
portraits and hemispheric laterality: A literature review,’’ Laterality, Asym-
metries Body, Brain Cognition, vol. 14, no. 6, pp. 545–572, Nov. 2009, doi:
10.1080/13576500802680336.
[39] Y. Yang, ‘‘Micro-expressions: A study of basic reading and the influencing
factors on production and recognition,’’ J. Educ., Humanities Social Sci.,
vol. 26, pp. 1048–1053, Mar. 2024.
[40] Z. Xing, G. Ma, L. Wang, L. Yang, X. Guo, and S. Chen, ‘‘Toward
visual interaction: Hand segmentation by combining 3-D graph deep
learning and laser point cloud for intelligent rehabilitation,’’ IEEE Inter-
net Things J., vol. 12, no. 12, pp. 21328–21338, Jun. 2025, doi:
10.1109/JIOT.2025.3546874.
[41] Z. Xing, Z. Meng, G. Zheng, G. Ma, L. Yang, X. Guo, L. Tan,
Y. Jiang, and H. Wu, ‘‘Intelligent rehabilitation in an aging population:
Empowering human–machine interaction for hand function rehabilitation
through 3D deep learning and point cloud,’’ Frontiers Comput. Neu-
rosci., vol. 19, May 2025, Art. no. 1543643, doi: 10.3389/fncom.2025.
1543643.
214120
VOLUME 13, 2025

## Page 14

S. Seifzadeh et al.: Visual Perception and Sensory Engagement in ASMR Videos
[42] G. Farnebäck, ‘‘Two-frame motion estimation based on polynomial expan-
sion,’’ in Proc. Scandin. Conf. Image Anal., vol. 2749, 2003, pp. 363–370,
doi: 10.1007/3-540-45103-X_50.
SAHAR SEIFZADEH received the M.Sc. degree
in artificial intelligence. She is currently pursu-
ing the Ph.D. degree in biomedical engineering
with Gdańsk University of Technology, Poland.
Her research focuses on the neurophysiological
mechanisms of auditory and visual stimulation,
with a particular emphasis on Autonomous Sen-
sory Meridian Response (ASMR). She has been
investigating ASMR through multiple approaches,
including neurophysiological and psychological
measurements, for more than seven years. She also contributed to an
international clinical neuroscience project on auditory attention and con-
sciousness during her internship at the Mind, Brain, and Behaviour Research
Centre in Granada, Spain. Her broader research interests include affective
neuroscience and non-pharmacological interventions for anxiety treatment
and emotional regulation. She was a recipient of the IBRO Young Brain
Researcher Award in 2019 (South Korea) and the Amazon Research Award
in 2025 (Poland) for her doctoral research on AI-driven analysis of auditory
stimuli in ASMR.
EBRAHIM AZIZI received the Bachelor of Sci-
ence degree in physics from the Vali-e-Asr Uni-
versity of Rafsanjan, Kerman, Iran, in 2011, the
Master of Science degree in condensed matter
physics from the University of Isfahan, Isfahan,
Iran, in 2013, and the Master of Science degree
in telecommunications engineering from the Poly-
technic University of Milan, Milan, Italy, in 2022.
He is currently pursuing the Ph.D. degree in elec-
trical and computer engineering with Texas Tech
University, Lubbock, Texas, USA. From 2021 to 2022, he was a Visit-
ing Research Scholar with ETH Zurich, Zürich, Switzerland. His research
focuses on hardware–software co-design, hardware design, and prototyping
for edge AI systems, alongside developing emerging computing architectures
that accelerate artificial intelligence applications.
MAJID BEHZADPOUR received the B.Sc. degree
in software engineering from Azad University of
Qazvin in 2015, and the M.Sc. degree in informa-
tion technology engineering from the University of
Tehran, in 2020. Since 2024, he has been conduct-
ing research with the Nanomagnetic Biosensors
and Devices Lab, Texas Tech University, and he
has been admitted to the Ph.D. program there start-
ing in 2025. His research has focused on image and
video processing, computer vision, and machine
learning, with applications ranging from medical imaging to multimedia
systems. His research interests include image and video processing, machine
learning-assisted healthcare, deep learning, and medical imaging.
KAI WU (Senior Member, IEEE) received the
bachelor’s degree in electrical engineering from
Northwestern Polytechnical University, China,
in 2013, and the Ph.D. degree in electrical engi-
neering from the University of Minnesota, USA,
in 2017. From 2017 to 2020, he served as a
Postdoctoral Fellow with the University of Min-
nesota, followed by a role as a Researcher five
from 2020 to 2022. Currently, he holds the posi-
tion of an Assistant Professor with Texas Tech
University. His research focuses on various areas, including machine
learning-assisted healthcare, neuromorphic computing, magnetic biosensors,
magnetic nanomaterials, and magnetic particle imaging (MPI).
BOŻENA KOSTEK (Senior Member, IEEE) is
currently a Professor with the Faculty of Electron-
ics, Telecommunications and Informatics, Gdansk
University of Technology (GUT), Poland. She has
supervised more than 300 master’s and engineer-
ing works and 25 doctoral theses. She has also led
a number of research projects. She has presented
more than 600 scientific papers in journals and at
international conferences. She has also published
three books related to multimedia applications.
Her main scientific interests are signal processing, psychoacoustics, mul-
timedia, music information retrieval, cognitive and behavioral processing,
as well as applications of machine learning to the mentioned domains. She is
a corresponding member of the Polish Academy of Sciences and a fellow of
the Audio Engineering Society and the Acoustical Society of America. She is
a recipient of many prestigious research awards, including those of the Prime
Minister of Poland (twice), the Ministry of Science, and the Polish Academy
of Sciences. She was the Editor-in-Chief of Journal of the Audio Engineering
Society, an Associate Editor of IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH,
AND LANGUAGE PROCESSING, and the Guest Editor of JASA, JIIS, and JAES.
VOLUME 13, 2025
214121
