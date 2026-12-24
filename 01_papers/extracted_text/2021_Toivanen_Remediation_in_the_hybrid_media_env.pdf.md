## Page 1

new media & society
2022, Vol. 24(9) 2127­–2152
© The Author(s) 2021
Article reuse guidelines: 
sagepub.com/journals-permissions
DOI: 10.1177/1461444821992701
journals.sagepub.com/home/nms
Remediation in the hybrid 
media environment: 
Understanding countermedia 
in context
Pihla Toivanen
Aalto University, Finland; University of Helsinki, Finland
Matti Nelimarkka
University of Helsinki, Finland; Aalto University, Finland
Katja Valaskivi
University of Helsinki, Finland
Abstract
We examine the position of five online-only ‘countermedia’ publications often publicly 
labelled as ‘fake media’ and use them to indicate how the ‘post-truth era’ takes place. 
Both academic and public discussions perceive countermedia as separate and distinct 
from the established, professionally produced journalist media outlets. We argue that 
the studied outlets are an integral part of the hybrid media environment. Our data show 
countermedia mainly remediate content initially published by professional Finnish media. 
We also suggest that media references are used strategically to explicate a relationship 
with mainstream media, as there are different ways of remediating the mainstream 
media content. This evidence contributes to the growing body of work criticising the 
usage of the ‘fake media’ concept and attempts to create a more nuanced understanding 
of countermedia’s role in its contexts. Furthermore, we suggest remediation as a lens 
may help scholars understand the integrated hybrid media environment.
Keywords
Computational media studies, countermedia, intermedia agenda setting, link network 
analysis, post-truth era, remediation
Corresponding author:
Matti Nelimarkka, University of Helsinki, Unioninkatu 35, (PO Box 18), Helsinki 00014, Finland. 
Email: matti.nelimarkka@helsinki.fi
992701 NMS0010.1177/1461444821992701new media & societyToivanen et al.
research-article2021
Article

## Page 2

2128	
new media & society 24(9)
Introduction
Digital technologies have accelerated intertwining ‘old’ and ‘new’ media logics, forming 
a hybrid media environment. In response, traditional political news cycles turn into ‘polit-
ical information cycles’ combining traditional journalism and online interaction of differ-
ent actors (Chadwick, 2013; Ojala et  al., 2018). Beyond changes in the news cycle, 
hybridisation has had various profound impacts on the media environment. For example, 
it has become increasingly easy to establish media outlets in the digital domain. Similarly, 
the role of professional journalistic media as a gatekeeper of public discourse has 
decreased. Hybridisation of the media environment changes how we perceive and analyse 
media events (Sumiala et al., 2018; Valaskivi et al., 2019) and understand the relationship 
of affectivity and media (Papacharissi, 2015). Combined, the transforming media formats 
and genres and the decrease of gatekeeping have contributed to increased content confu-
sion and resulted in a difficulty of separating editorial content from advertisements or 
from made-up stories (Einstein, 2016). These changes have been examined under the 
broad label of ‘the post-truth era’, where ‘fake news’ is seen as a disturbance in democ-
racy. The concept of fake news is also rhetorically used to legitimise professional journal-
ism as the gatekeeper (among many others, Carlson, 2018; Lazer et al., 2018).
Extensive interdisciplinary scholarly efforts have been put into defining fake news 
and discussing the definitions (Farkas and Schou, 2018; Habgood-Coote, 2018; Tandoc 
et al., 2018) and methods to detect fake news and mitigate them (Ciampaglia, 2017; 
Kirchner and Reuter, 2020; Lazer et al., 2018), examining specific cases where fake 
news is prominent (Nelson and Taneja, 2018; Pyrhönen and Bauvois, 2019) and under-
standing contextual and media system factors in relation to fake news (Humprecht, 
2018). Some attention is also paid to contextualise the post-truth era in relation to the 
transformations in the media environment and various forms of hybridisation taking 
place in said media environment. According to Bennett and Livingston (2018), the news 
articles that seem to be completely false can appeal to deeper emotions in some popula-
tion groups supporting anti-democratic development. Waisbord (2018) argues that the 
key challenge of misinformation is not its falsehood but the resulting transformation of 
the public sphere, leading to more multi-layered and chaotic communication. Because of 
this, several media and communication scholars have requested more nuanced percep-
tions on the post-truth era, countermedia and fake news (e.g. Bennett and Livingston 
2018; Farkas and Schou, 2018; Habgood-Coote, 2018; Tandoc et al., 2018). Beyond 
these debates, in other disciplines and public discussions, it is nevertheless common to 
consider the issue with a clear-cut true-false dichotomy. Therefore, mitigation of the 
issue is mostly attempted assuming a binary classification (e.g. Kirchner and Reuter, 
2020; Lazer et al., 2018).
Responding to the need for more versatile methods to analyse the ‘fake news’ phe-
nomenon, our study asks, How do online-only news outlets that counter mainstream 
media interact with mainstream media?1 In order to shed light on the complex relation-
ship between ‘mainstream media’ and ‘countermedia’, we draw on the concept of reme-
diation, the idea that all media builds on other media (Bolter and Grusin, 1998, p. 55), 
which is important in the early era of new media research. In other words, any form of 
mediation depends on earlier acts of mediation. This is also true for countermedia outlets 

## Page 3

Toivanen et al.	
2129
– even if unwittingly – as they claim to be the harbinger of the ‘truth’ concealed by main-
stream media. Therefore, they actively work along with mainstream media to shape issue 
agenda (Guo and Vargo, 2018). Thus, in this article, we use the concept of remediation 
to illustrate the reproduction and alternations of media genres in circulation from context 
to context. We also demonstrate how content production practises evolve in the hybrid 
interaction of different ‘news’ outlets.
Our work is based on the analysis of content published in five Finnish online-only 
countermedia. Given the scale of data, we analyse content using computational tech-
niques: supervised machine learning and network analysis. Our analysis illustrates how 
remediation can be examined in terms of circulation of media content. We choose to 
analyse Finnish media to contribute to a perspective of countermedia beyond the Anglo-
American setting. Many characteristics of the Finnish media environment make the pub-
lication of fabricated facts and content containing disinformation more difficult than in 
the United States (Humprecht, 2018). Based on our analysis, we observe that remedia-
tion is a common strategy for all studied Finnish online-only countermedia outlets. 
Furthermore, we identify different styles of how the content is remediated and observe 
differences in the origins of the content remediated across styles and countermedia out-
lets. Based on these results, we discuss the benefits of using remediation as a framework 
for examining hybrid media environments.
The article is structured as follows. First, we present how the hybrid media environ-
ment has been conceptualised and how these formulations highlight the importance of 
examining remediation as a feature of the hybrid media environment. We then connect 
remediation with the research of countermedia and explicate our research questions. 
Next, we move onto describing the research context, our data set and the mixed-methods 
analysis strategy. In our results, we demonstrate how countermedia remediates main-
stream media content and which media outlets are being remediated. Based on our find-
ings, we discuss how our work continues to criticise the idea of the post-truth era and 
highlights the importance of understanding countermedia in context. Finally, we discuss 
the benefits of using remediation as an overarching concept to examine the hybrid media 
environment.
Hybrid media environment and remediation
In recent years, hybridity has become one of the most widespread concepts in media and 
communication studies for discussing our contemporary media environment. The versa-
tile uses of hybridity include intertwined development of practises and formats between 
social media and legacy media (Chadwick, 2013), convergence of producing and con-
suming media (Jenkins, 2006), globality of media circulation (Kraidy, 2005; Sumiala 
et al., 2018), co-agency of human and technological actors in the media environment 
(Latour et al., 1993; Sumiala et al., 2018) and even in new roles of platform companies 
as the gatekeepers for publicity (e.g. Bro and Wallberg, 2015; Nelimarkka et al., 2019).
Hybridity also impacts how we understand different types of content or genres in 
media. To illustrate these, Einstein (2016) speaks about content confusion, describing 
how advertising disguises itself in forms that are indistinguishable from news formats (or 
fictional genres). There is similar content confusion in the field of news, where fact and 

## Page 4

2130	
new media & society 24(9)
fabrication might seem alike in form. Tandoc et al. (2018) suggest that beyond disinfor-
mation or propaganda, legitimate genres, such as satire and fabrication, contribute to the 
publication of false news stories and might cause further confusion. Countermedia utilise 
this confusion by reframing mainstream media stories (Boyd-Barrett, 2007).
Studies of countermedia have focused on conceptual investigations on the phenomena 
(Boyd-Barrett, 2007; Farkas and Schou, 2018; Tandoc et al., 2018), audiences and circu-
lation of countermedia stories (Allcott and Gentzkow, 2017; Lazer et al., 2018; Nelson 
and Taneja, 2018; Pyrhönen and Bauvois, 2019), the impact of these stories on citizens’ 
behaviour (Lazer et al., 2018; Silverman, 2016) and conditions that have enabled coun-
termedia to emerge (Humprecht, 2018). Computer-science-oriented scholars have also 
put significant emphasis on detecting countermedia stories (Ciampaglia, 2017; Lazer 
et al., 2018). These lines of research examine countermedia separately, without the con-
text of the wider hybrid media environment. We argue that countermedia outlets actively 
imitate and simultaneously challenge the perceived mainstream media through adapting 
practises, formats and even content from the latter.
To examine countermedia in the context of the hybrid media environment, we expand 
on the remediation theory. This theory suggests that ‘the media [is] constantly comment-
ing on, reproducing and replacing each other’; thus, media content is dependent on previ-
ous mediation (Bolter and Grusin, 1998: 55). Bolter and Grusin point out that remediation 
has been considered a means of reform, indicating that a new medium is always better 
than the older one and will bring different, better forms of participation and democracy. 
We will next elaborate on how remediation serves as an umbrella concept for studying 
the hybrid media environment.
Remediation styles: How is content remediated?
The flow of content and ideas between different media are studied under intermedia 
agenda-setting research. This research highlights that media co-exist and influence each 
other. Classical studies in this field have examined how news topics in one media outlet 
are influenced by topics discussed in other media outlets or how the agenda of a medium 
is set in the context of other media. Nowadays the framework is also used to study the 
relationship between social media and mainstream media (Rogstad, 2016; Su and Borah, 
2019). Intermedia agenda setting has rarely been used to study countermedia; we have 
found two examples demonstrating that there are flows of ideas and content between 
countermedia and mainstream media. Guo and Vargo (2018) show that countermedia 
react to content on other media sites. This suggests that intermedia agenda setting occurs 
at least to some extent between countermedia and mainstream media. These results, how-
ever, suggest selectivity. For instance, news stories on Trump were more prominent on 
countermedia sites than those related to Clinton in the 2016 US presidential election cov-
erage (Guo and Vargo 2018). However, it is unclear whether countermedia can influence 
the agenda of mainstream media. Vargo et al. (2018) showed circulation of misinforma-
tion content between countermedia and partisan media sites, while this was not observed 
to take place between countermedia and mainstream news media. From these findings, the 
role of countermedia on influencing mainstream media or vice versa is unclear. Based on 
these results, it is inconclusive whether countermedia had an impact on affective 

## Page 5

Toivanen et al.	
2131
dimensions of mainstream media reporting rather than the media agenda (Guo and Vargo 
2018) or whether there was no clear effect whatsoever (Vargo et al. 2018).
The mixed results can be explained by different focus on the content. Guo and Vargo 
(2018) examined both content and its affective dimensions, while Vargo et al. (2018) 
examined content only. Focusing on content seems to be more aligned with traditional 
intermedia agenda-setting studies. However, in the case of countermedia, more nuances 
may be required to understand the flow between media outlets. Evidently, only focusing 
on content alone does not capture what countermedia do.
Instead of focusing only on the flow of content (like intermedia agenda setting), we 
examine how content is remediated. We recognise that there are different styles that 
media can use when doing remediation. One remediation style available for counterme-
dia is to adapt mainstream media content and transform its salient aspects to fit counter-
media’s perceived reality. Such reframing has been observed as one style in previous 
research: the news story is presented in a different perspective (Boyd-Barrett, 2007). In 
an online media environment, resources are limited for original content production. This 
remediation style may therefore be useful (see Castells, 2011; Meraz and Papacharissi, 
2016, among others). However, this type of remediation style would not be detected by 
observing flows of content between mainstream media and countermedia. Reframing is 
not only about content flow but more importantly about how countermedia use and 
change mainstream media content. Remediation styles highlight that countermedia make 
choices about how to present the content being remediated. This is true for all media. 
Media stories – even if they have unique frames – are an assemblage of other media 
stories (Bell, 1991). The assemblage creation is an active choice where various styles can 
be envisioned, including direct remediation without any distortions. Reframing content 
demonstrated one style of remediation, where the remediation process distorts the origi-
nal content. However, as researchers have not focused on remediation, we do not know 
about the inventory of different styles available during remediation choices.
Origins of remediation: Whose content is remediated?
To understand remediation, we must also examine which actors are involved in it: Who 
is remediating whose content? For example, Mallapragada (2010) shows how remedi-
ated content was consciously chosen from a political perspective to support certain 
established actors. Moving forward, Chouliaraki (2015) highlights how amateur content 
was remediated to emphasise authenticity. In other words, politically important aspects 
such as authenticity and affective reactions drove the origin of the content chosen for 
remediation. To understand actors, it is important to remember that remediation takes 
place in a network of media outlets (Bolter and Grusin, 1998).
Hyperlinks are a tangible demonstration of remediation. They allow users to move 
from one website to another and from a news story to a source or another news site. This 
is how hyperlinks create an affordance in websites (Hutchby, 2001), which allows crea-
tors of websites to establish connections between different content, actors and organisa-
tions. There is a long tradition of studying hyperlinks (e.g. Maier et al., 2018; Rogers, 
2017) because of the affordances hyperlinks provide in connecting organisations and 
actors, understanding structures and identifying alliances. Sometimes a hyperlink is seen 

## Page 6

2132	
new media & society 24(9)
to indicate an endorsement of content (Rogers, 2017), and given how links are used in 
search engines to create relationships between two sites, this interpretation has some 
validity. Furthermore, a hyperlink is a strategic and explicated relationship: remediation 
is made visible when content is linked or named. This is how following hyperlinks con-
tributes to understanding relationships between actors in remediation activities.
Hyperlinks are rarely used by journalists and media sites (Himelboim, 2010; Karlsson 
et al., 2015). When they are used, they are used for specific purposes, such as to provide 
access to background information on the discussed matter (De Maeyer, 2012; De Maeyer 
and Holton, 2016), to increase transparency of the writing process (De Maeyer and 
Holton, 2016), to cite information from other sites or stories (Ryfe et al., 2016), to give 
credit for the content to other journalists (De Maeyer and Holton, 2016) or to increase the 
piece’s legitimacy and credibility (De Maeyer and Holton, 2016; Duffy et al., 2017). 
According to Duffy et al. (2017), linking is also used as a way to introduce illustrative 
additions, such as user-generated content. These usages suggest that in mainstream 
media journalism, linking is utilised to increase the trustworthiness of a news story and 
perhaps also to increase the transparency of journalistic practises.
Summary and research questions
We argue that research on countermedia has focused on countermedia in a void. This 
approach is not sufficient in the hybrid media environment in which different media 
forms, genres and outlets have an impact on each other and take part in the circulation of 
meanings and content (for these ideas of hybridity, see Bro and Wallberg, 2015; 
Chadwick, 2013; Jenkins, 2006; Kraidy, 2005; Latour et al., 1993; Sumiala et al., 2018). 
We contribute to this field by exploring the idea of remediation across different media as 
a guiding concept of the analysis. To illustrate countermedia through remediation lenses 
and address challenges in countermedia studies, we emphasise two dimensions.
First, although scholars have been interested in the circulation of content and ideas 
between countermedia and mainstream media, results have been mixed (Guo and Vargo, 
2018; Vargo et al., 2018). As it appears, the reason for mixed results is in differences of 
focus – either on content or its representation. We argue that the latter, more extensive 
focus, is in order. Therefore, from traditional analysis of content flows, as we shift our 
focus to the representation of content, the question widens into styles of remediation. For 
example, one can envision that remediation can be supporting, derisory or even challeng-
ing the mainstream media and their agenda. To understand the styles further, we acknowl-
edge that media stories in the hybrid environment often actually are assemblages of other 
media stories (Bell, 1991). In the context of countermedia and remediation, the style rep-
ertoire is nevertheless still unclear. To examine this, we pose the following questions:
RQ1a: What styles do countermedia use when remediating mainstream media?
RQ1b: Are there differences of style depending on what media outlet is the object of 
remediation?
RQ1c: Do styles of remediation change over time?

## Page 7

Toivanen et al.	
2133
Second, while hyperlink analysis is often used to study relationships between 
organisations (e.g. Maier et al., 2018; Rogers, 2017), we are not aware of studies that 
would have utilised hyperlinks when examining the relationship between counterme-
dia and mainstream media. This approach, however, would seem pertinent as links 
are used to build trust between journalists and their audiences in journalistic media 
(De Maeyer, 2012; De Maeyer and Holton, 2016; Duffy et al., 2017). The issue of 
whose content is remediated is also a political question (Chouliaraki, 2015). An anal-
ysis of organisational relationships and the politics of remediation processes is fea-
sible in increasing the understanding of the hybrid media environment. To understand 
these relationships and move to discuss the politics, we ask the following 
questions:
RQ2a: What media sources are being remediated by countermedia?
RQ2b: Are there differences among various countermedia sites?
Data and method
Study context
Finland has a strong media sector with a high media circulation and trust in mainstream 
media (Newman et al., 2017). While political polarisation has been increasing, the level 
is still low in cross-national studies (Palonen, 2017). Furthermore, the media ecosystem 
is not extensively market-driven and is supported by the state in various ways such as 
laws for protecting press freedom, press subsidies and a strong public-service broad-
casting system (Hallin et al., 2004).
In other words, our overall question about remediation and countermedia sites is in 
a context where professional mainstream media have high legitimacy and social rel-
evance. These features can limit the operations of countermedia sites. For example, 
the significant role of tax-funded public broadcasting has been posited to mitigate the 
impact of non-factual or biased news reporting (Humprecht, 2018). Similarly, high 
subscription rates of newspapers and trust in news media as well as lower political 
polarisation limit the expansion for countermedia sites. Therefore, this study widens 
perspectives on countermedia, which are currently predominantly studied in the con-
text of the United States. Cross-national studies have suggested that the modus oper-
andi of countermedia sites is highly contextual (Farkas and Schou, 2019; Humprecht, 
2018; Pyrhönen and Bauvois, 2019). Our work contributes to this increasing body of 
knowledge.
Despite media environmental features potentially limiting countermedia, Finland has 
had its fair share of countermedia outlets. Studies on these countermedia sites have demon-
strated how they act as politically charged alternative knowledge authorities in the Finnish 
media environment (Ylä-Anttila, 2018). Motives for people reading and circulating content 
produced by countermedia have also been studied (Noppari and Hiltunen, 2017; Noppari 
et al., 2020). Findings contribute to the international field on countermedia research but do 
not answer how countermedia are positioned in the wider media environment.

## Page 8

2134	
new media & society 24(9)
Data collection and pre-processing
We applied a two-source process to choose the countermedia outlets for our study. First, 
we used previous academic research that identified MV-media as a countermedia site 
(Noppari and Hiltunen, 2017; Ylä-Anttila et al., 2019; Ylä-Anttila, 2018). To increase the 
sample, we included sites recognised as countermedia by mainstream media. We used 
listings by Vehkoo (2016), which identifies populist ‘fake news’ sites in Finland. Vehkoo 
is an award-winning freelance journalist specialising on topics related to disinformation, 
fact-checking and the post-truth era. We ended up excluding some of the outlets on 
Vehkoo’s list, as they were no longer online. One was excluded because it operated only 
in tabloid format with no online presence. Based on this process, we chose to explore 
MV-media (translated in English: WTF-media), Nykysuomi (‘Contemporary Finland’), 
Uutismaailma (‘News of the World’), Finnleaks and Kansalainen (‘Citizen’). None of 
these sites were part of the Council for Mass Media (CMM), the self-regulation body for 
professional journalistic media in Finland. MV-media is clearly the largest of these out-
lets (see Table 1 for distribution).
The data were collected via web scraping, with 52,003 articles collected in total. The 
data consist of content from August 2014 through 1 March 2018 and were collected dur-
ing January, February and March 2018. The web-scraping approach allowed us to collect 
both the textual content and the structured mark-up (HTML). This mark-up exposed 
factors related to the layout, such as image position and the use of stylistic features (e.g. 
quotations, subheadings and use of boldface).
Given that these are online publications, we were concerned about missing data, that 
is, articles removed after initial publication. To verify our data set, we checked that the 
overall volume and shape of distribution over time for MV-media were similar to previ-
ously documented findings (Nieminen, 2018). Furthermore, we verified that when there 
was a year without data from a medium, the medium in question was not in operation in 
those years. These checks assured us that missing data were not a major concern with the 
data set.
To address RQ1, the reframing processes of Finnish countermedia sites, we explored 
a single case only, MV-media.2 The single-case-study approach addresses validity con-
cerns and provides us with findings on the most active countermedia site.
To answer RQ2, we needed information on the sources of the articles. These were 
extracted in the pre-processing stage with computational tools. We identified URLs and 
hyperlinks as well as other identifiable sources (such as those listed under ‘Sources’ at 
Table 1.  Articles per year, by medium.
Medium
2014
2015
2016
2017
1–2/2018
Total
MV-media
372
9947
15,266
10,875
1017
37,477
Nykysuomi
0
0
927
4371
–
5298
Uutismaailma
284
2798
2381
1239
–
6702
Kansalainen
0
147
833
1422
–
2402
Finnleaks
0
79
0
0
–
79

## Page 9

Toivanen et al.	
2135
the end of an article) from the article data. To simplify comparison between these sources, 
we manually edited the identifiable sources into hyperlink form. For example, ‘Source: 
Daily Mail’ was transformed into ‘http://www.dailymail.co.uk/’. There is a difference 
between an outlet referring to a general source this way and giving a direct link. 
Nevertheless, an indirect reference indicates countermedia’s attempt to identify how 
other media sites have published content about the topic. Finally, we cleaned the data set 
of hyperlinks related to advertising. Importantly, to avoid misrepresenting the number of 
sources in the article, we focused only on unique sources cited – not on the number of 
citations in each article. Otherwise artificial inflation could occur when the same source 
would be indicated both with a hyperlink in the text and at the end of the text. Via this 
approach, we identified 7650 unique sources in total.
Analysis methods
To answer RQ1a, we conducted an analysis in two stages (see Figure 1 for an overview). 
First, we performed traditional qualitative analysis, identifying the remediation phenom-
enon. The process was similar to frame analysis, where scholars analyse which aspects 
of perceived reality are made more salient than others (Entman, 1993). The approach has 
mainly been used to study framing of issues in news, examining how a particular topic is 
framed in news stories (classic topic is the different issues related to nuclear power; 
Gamson, 1989). Our focus was different as we did not study the framing of an issue but 
focused on understanding how each article related to the mainstream media source dis-
cussed and how the article remediated mainstream media content. To systemise our 
approach, we iteratively developed a classification framework to form a codebook. After 
this, the coding was tested by two researchers. Disagreements were discussed, and the 
codebook was further clarified. Finally, we carried out validation of these models and 
computed the intercoder reliability on the classification, achieving a good intercoder reli-
ability (Cohen’s κ $$ 0.59, seen good by Fleiss et al., 2013). Finally, a random sample of 
1000 articles containing references to mainstream media (9.9% of all such articles) was 
classified in accordance with the final codebook, shown in Table 3.
Other research questions (RQ1b and RQ1c) required classification of all articles that 
made a media reference. Because the total number of remediated links in MV-media was 
10,085, computational analysis was suitable for the classification task. In terms of meth-
odology, computational frame analysis can be approached via either supervised (Burscher 
Countermedia 
dataset
5 outlets
51 958 articles
Single coutermedia 
37 477 articles
Manual and iterative 
content classification
Styles of remediation 
for all MV lehti articles
Good interceder 
reliability
(Cohen Kappa 0.59)
RQ1a
RQ1b
RQ1c
Automated 
classification using 
supervised machine 
learning
Good machine 
learning reliability
(F[1]-score 0.83)
Automated link 
extraction
Link classification and 
identification of 
mainstream media 
links
Analysis of remediation 
sources across counter 
media sites
RQ2a
RQ2b
Figure 1.  Steps in the data analysis process.

## Page 10

2136	
new media & society 24(9)
et al., 2014) or unsupervised (Greussing and Boomgaarden, 2017; Hellsten et al., 2010; 
Miller, 1997; Nicholls and Culpepper, 2020; Pashakhin, 2016) machine-learning meth-
ods. The latter does not produce theory-motivated categorisations; their outputs (such as 
the topics of Pashakhin, 2016) then need to be interpreted as frames (Carragee and Roefs, 
2004). We used supervised machine-learning methods for this task to avoid the ex-post 
theorisation of categories produced by unsupervised machine learning. This ensured that 
our computational frame analysis corresponded to the qualitative work we conducted to 
understand the phenomenon and the idea of remediation analysis.
We used best practises from supervised machine-learning methods. We used the Tree-
based Pipeline Optimization Tool (TPOT; see Olson et al. [2016] for details) to explore 
several models and hyperparameters to find the model with the greatest overall accuracy. 
The machine-learning models consider random forest models, linear models and support 
vector machines (SVMs), among others, and their suitability for the problem (Olson, 
2018). Working on the basis of the model optimisation, we used a random forest model 
(Breiman, 2001; Ho, 1995), which is an extensively used model capable of both regres-
sion and classification (Liaw and Wiener, 2002; Lichtenwalter et al., 2010; Weng et al., 
2013). The strengths of the random forest model for this task are its robustness for over-
fitting to the minor features and ease of using it (Liaw and Wiener, 2002).
We used features focused on word counts, the media relationship and the style (see 
Table 2 for details) and achieved accuracy of 85% for the test data. For the F[1]-score, 
we achieved a weighted average of 0.83 and unweighted average of 0.63. These were 
good enough to warrant further analysis. The final proportions described in the article 
have been adjusted to minimise classification errors (Hopkins and King, 2010).
Table 2.  Features considered in the machine-learning task.
Word-use-related features
  •  Term frequency–inverse document frequency (TF–IDF), indicating how important a word 
is for a document in a corpus (Jones, 1972; Robertson, 2004)
  •  Number of characters in each article (length)
  •  Use of special characters (such as ‘!’ or ‘?!’)
  •  Frequency of properties of proper nouns in the articles
Media relationships
  •  How many times a given article refers to mainstream media
  •  Position properties of links and iframe tags (often used to embed a video), such as the 
average and greatest distance between two links
Style features
  •  Number of various HTML tags indicating styles: ‘< strong >’, etc.
  •  Features of block quotes and boldface text, such as the number of items and their 
average length (in characters)
  •  Number of characters in the article before the first image
  •  Proportion of words written in ALL CAPS
  •  Properties related to image size: the largest image’s height and width and the average 
image height and width
  •  Properties of image captions, such as the proportion of proper nouns used and the 
average caption length

## Page 11

Toivanen et al.	
2137
To answer RQ2a and RQ2b, we used network analysis (see Figure 1 for an overview). 
The two-mode network consists of countermedia sites and their sources. To better under-
stand the role of sources in the media environment, we further grouped them into catego-
ries that reflect the type of information source. We used previous classification by 
Nelimarkka et al. (2018) to examine different publishers based on their scope (national 
media, local media, international media) or publisher (media published by political par-
ties, organisation-published media) (see Table 4 Panel A for summary). Overall, the clas-
sification framework covered 73% of the domain occurrences in the countermedia 
articles, which was enough in light of the power-law nature of domain occurrences (i.e. 
sites not classified had a small number of occurrences).
To describe the media environment perspective, we drew a force-directed network 
map of media sites and sources used, and then conducted basic network analysis of 
degree in the network. Furthermore, we examined whether the countermedia sites dif-
fered in profile (i.e. whether they diverged from each other in the kinds of sources used). 
For this purpose, we utilised χ2 testing to check for differences.
Findings
RQ1: Ways of remediation
Our first dimension of remediation focused on content and the ways countermedia reme-
diates mainstream media content. We analysed only articles that included a reference to 
a mainstream media outlet. This meant that we analysed 31.5% of the articles published 
by MV-media (we conducted a single-case study; see Note 2 for further details). This 
proportion already indicates that remediation is not a rare occurrence. Over 10,000 arti-
cles remediated mainstream media content. We return to this later for RQ2, where we 
examine several countermedia sites.
Next, we conducted a manual classification to understand what kinds of styles of 
remediation are used in the countermedia site. We iteratively classified a random sample 
of 100 MV-media articles. During this process, we observed three distinct styles of reme-
diating content. These styles were not media frames in the traditional sense, but rather 
they emphasised how the countermedia sites refashion content from mainstream media 
(see Table 3 for details). The styles show that the remediation process is not a one-to-one 
replication of the content, but rather countermedia sites edit the content so that it fits into 
their perceived reality or the media frames they seek to deliver to their audiences. After 
the iterative process, we conducted a validation using intercoder analysis. A good 
Cohen’s κ (0.59) was achieved in the final stage, suggesting that the classification was 
solid for further analysis (Fleiss et al., 2013). Based on this, a total of 1000 articles were 
classified for machine-learning analysis.
When examining remediation on a countermedia site (see Table 3), we observed that 
there are differences in the degree of original content produced by the countermedia site 
in these news stories. Category 3, original narrative, showed that countermedia sites can 
produce original content but still remediate mainstream media sites. The content remedi-
ated from mainstream media is surrounded in a novel narrative, and mainstream media 
ideas are used to supplement their content and provide additional evidence.

## Page 12

2138	
new media & society 24(9)
Categories 1 and 2 demonstrated more similarities with the mainstream media con-
tent, indicating a lower degree of original content production. Because of this, one might 
even argue that a strong intermedia agenda-setting effect is taking place. When a topic 
such as refugees is discussed in the mainstream media, the countermedia react by pub-
lishing a story about refugees. However, closer inspection showed that such thematic 
similarities did not capture the complexity of the remediation process. Instead, the stories 
seemed to challenge mainstream media while remediating the stories.
Table 3.  Three remediation styles used in countermedia sites.
Style category 1: Criticising journalistic media
Articles in the first style category demonstrated criticism of mainstream media. Examples 
include calling on readers to boycott ‘the media’, describing and highlighting mistakes by 
mainstream media outlets and offering opinions critical of the operations of mainstream media. 
Furthermore, the articles featured discussion of mainstream media ‘hiding facts’ or censoring 
viewpoints. Two examples follow.
  •  Title: ‘Iltalehti’s propaganda-revealing image, which (image) follows Islam!!’
  •  Title: ‘Official media give such a weak overview of the episodes (related to crimes) in their 
news reviews that even the Milkman from Omaha doesn’t believe that!’
Style category 2: Reframing content from mainstream media
Articles in the second style category reframed mainstream media articles. They addressed 
a similar topic and sometimes the same story as the source articles, which sometimes were 
quoted or even copied verbatim for the countermedia article when the story supported 
the agenda. The reframing occurred by adding content that changed the suggested reading 
from what the mainstream media intended. Some countermedia articles contained additional 
references to support their perspective, such as links to government agencies’ data on the 
topic. Two examples follow.
  •  Title: ‘The City of Kitee answered, “No space for immigrants!!”’
Block quote: ‘The City does not have space where we could temporarily house 100 
immigrants . . .’ (text adapted from mainstream media article).
‘This is the city council’s response to government officials looking for reception centres 
[where immigrants can be held]’.
  •  Item: ‘Purra argues that the Refugee Convention allows freedom of action, and 
nation-states may interpret the convention in a stricter sense’ (boldface added 
by MV-media to text copied from mainstream media).
Style category 3: Building a new narrative with references to journalistic stories
The articles in the final style category differ in topic and narrative from the pieces referenced. 
The citations from mainstream media are used to support the narrative of the countermedia 
articles on the topics. Furthermore, we observed that the topic and story could be adapted 
from a non-mainstream media source, such as social media or blog posts – using approaches 
like those employed for the reframing category. Two examples follow.
  •  Title: ‘Does the government hide cancer and epilepsy treatments from Finns?’
‘. . . More sources about this story
A programme from CNN about this topic [link to CNN]’
  •  Item (in a long story discussing NATO as a danger to Finnish security):
‘A sign in the office of New Orleans mafia boss Carlos Marcello says [link to the 
Washington Post]’
Block quote: ‘Three can keep a secret if two are dead’ (text taken from the Washington 
Post article).

## Page 13

Toivanen et al.	
2139
We observed how countermedia remediated mainstream media content with the only 
purpose of criticising the mainstream media and challenging their trustworthiness 
(Category 2). An alternative approach to challenge mainstream media was to copy con-
tent at the story level but reframe the story to highlight countermedia’s perspectives, 
opinions and challenges (Category 1). This shows an advanced model of remediation. 
The content being remediated is transformed significantly to communicate a different 
media frame and political stance. Our inspection showed that this was achieved through 
small changes in the story, such as adding a few sentences of additional text or using 
stylistic features. In our analysis, these stories did not criticise the media outlets that 
published the story. Their aim was instead to give an alternative interpretation of these 
stories based on novel framing – the only original contribution to the story.
To quantify how much of these three different ways of mediation were used, we scaled 
the classification to cover all the over 10,000 articles that made a reference to mainstream 
media sources using machine-learning approaches. We observed that most remediated con-
tent was copied at story level and then reframed by the countermedia (81% of articles). The 
criticism frame was the second-most popular, with 10% of these articles belonging to that 
category, and the remaining 9% developed their own narrative and explicitly used main-
stream media for background information and sources. While these numbers were within 
our sample, it is worth mentioning that from all content published in MV-media, remedia-
tion through story-level copying forms was present in 26% of all articles. This signifies the 
importance of remediation as a mechanism for content production in countermedia.
Furthermore, the analysis on all content showed that the ways each mainstream media 
outlet are remediated differs for media outlets. This is the case when examining high-
level classification of media sources (see Table 4 Panel A, χ2 = 72.6, df = 18, p < .001) 
and individual high-circulation Finnish mainstream outlets (see Table 4 Panel B, χ2 = 
79.587, df = 8, p < .001).
At the high-level media genre classification, we show that, instead of writing all sto-
ries using the same pattern, different media categories as well as individual media outlets 
are subjected to specific remediation processes. For example, international and local 
media sources are used more extensively for story-level copying and reframing, poten-
tially as they are less familiar to nationwide readers and therefore have fewer potential 
targets for criticism. Instead, nationwide high-circulation mainstream media and politi-
cal party media, which have explicit political affiliations, seem to be more criticised by 
the countermedia outlet, potentially seeking to challenge the national mainstream media 
or rivalling political approaches. The situation with corporation, union and interest group 
media is mixed. They are highly criticised but also used extensively for original narra-
tives – potentially because of the specialist nature of these publications.
The detailed analysis per the 10 most popular media outlets (see Table 4 Panel B) illus-
trates the general observation further. The analysis reveals three outliers: YLE, Helsingin 
Sanomat and Ilta-Sanomat. These outlets are those most severely criticised in MV-media. 
YLE is the tax-funded national broadcasting company; Helsingin Sanomat has the highest 
circulation of news stories and is also considered ‘quality’ press, setting national media agen-
das; and Ilta-Sanomat is a sister magazine with a bit more yellow press focus. The rest of the 
media outlets are regional newspapers, where it seems that more focus is put to conduct story-
level copying than towards criticism. Thus, differences observed could present how 

## Page 14

2140	
new media & society 24(9)
examination of ways of remediation demonstrate how the countermedia position themselves 
in the Finnish media environment and how they ally or challenge specific media outlets.
Finally, we observe no temporal developments in remediation. As Figure 2 shows, our 
analysis did not reveal clear trends or evolution on the use of different ways of remedia-
tion during the observed timeframe. This suggests that the different styles of remediation 
appeared early in the existence of the outlet and seemed rather stable. This could be 
interpreted as indicating several things: it could be that the editors had strategic discus-
sions on how they could counter the mainstream media via remediation, the production 
resources would strongly favour specific forms of remediation or different authors have 
different styles of remediation. The strength of the copy-level story as remediation 
includes its easy production but may also describe the preferred styles these outlets have 
to engage with the wider media environment.
RQ2: Origins of remediation
Our second research question was about the sources: How do countermedia websites 
explicate used sources and sources that are used? Overall, our results say that counterme-
dia sites actively use sources. Most of the articles published (75.9%) indicated a source, 
either a reference or a link to external information that contributed to the content of the 
Table 4.  Types of framing processes.
A. Types of framing processes seen in the articles, by medium type (%)
Source type
Criticism
Story-level copying
Original narrative
All articles
10
81
9
International media
8
84
8
National media
12
78
10
Political party media
13
76
11
Local media
10
82
9
Corporate media
19
62
20
B. Types of framing processes seen in the articles, by medium type (%)
Medium
Criticism
Story-level copying
Original narrative
All articles
10
81
9
YLE
16
73
11
Helsingin Sanomat
21
62
17
Ilta-Sanomat
16
74
10
Iltalehti
12
79
10
Aamulehti
12
78
11
Turun Sanomat
12
78
10
Maaseudun Tulevaisuus
11
75
13
Kaleva
13
76
11
Keskisuomalainen
10
81
9
Savon Sanomat
13
76
11

## Page 15

Toivanen et al.	
2141
article. Three of the outlets, MV-media (85.3%), Nykysuomi (84.7%) and Finnleaks 
(84.8%), had high numbers in this regard, while Kansalainen (69.7%) and Uutismaailma 
(19.9%) seemed to be outliers wherein this practise is less common. To understand reme-
diation, we again focused on what appear to be media sources.
Our results indicate that referenced media sources are common in all five studied 
countermedia sites, being present in over one-quarter of all articles published by the 
media outlets. Table 5 shows the distributions of different media outlet types per coun-
termedia sites, indicating that countermedia differ in sources they use (χ2 = 103.19, df = 
20, p < .001). MV-media, Nykysuomi and Finnleaks actively remediate national media 
sources, while Uutismaailma and Kansalainen are less active in remediating them. 
Instead, Kansalainen is actively remediating international media outlets, and 
Uutismaailma is particularly active in remediating political media. There seems to be 
Figure 2.  Distribution of MV-media’s framing processes over time.
Table 5.  Sources cited by the five countermedia sites, by category.
Category
MV-media
Nykysuomi
Finnleaks Uutismaailma Kansalainen
National media
20.1%
23.4%
24.0%
16.6%
7.4%
Local media
3.2%
3.3%
1.0%
1.8%
1.0%
Organisation media
0.1%
0.0%
0.0%
0.0%
0.1%
Political party media
2.2%
2.3%
4.2%
4.8%
2.0%
International media
11.8%
15.1%
2.1%
5.6%
34.8%
News-like site
8.7%
1.6%
35.4%
1.3%
8.9%
Other links
54.0%
55.9%
33.3%
69.9%
45.8%
Media links present in 
an article
27.2%
33.6%
40.5%
3.4%
29.5%

## Page 16

2142	
new media & society 24(9)
overall less interest in remediating local media or organisational media. As the topics in 
focus of countermedia sites (such as immigration) are less local and more national, this 
is not surprising. Furthermore, we observed that countermedia sites are less active in 
remediating other news-like sites that share similarities with themselves. The cases of 
countermedia remediation mostly relate to using previous publications in the same coun-
termedia site as sources. These characteristics indicate that countermedia are actively 
engaged with the national media landscape.
A more detailed analysis shows that each countermedia site remediates various 
media sites (see Figure 3). There are a few central international, national and local 
media sources that are remediated across most of the countermedia sites. Each coun-
termedia site has a large pool of unique local and international sources that are not 
remediated by other actors. These differences demonstrate how remediation is not 
only from a selected few core sources but seeks to engage a spectrum of different 
media sites.
Therefore, we conclude that media sources are an important form of remediation for 
all countermedia sites. Furthermore, the origins of remediation are a versatile group of 
media sources, mostly from national or international media outlets. We observed differ-
ences between countermedia sites, which suggest remediation may be a more strategic 
choice than all countermedia sites reacting to breaking news of a few selected important 
media outlets. Based on these, we consider that countermedia sites may have a rich per-
spective of media narratives that they seek to remediate and challenge. They also take 
part in remediating international media debates in Finland.
Figure 3.  Map of the five countermedia sites (in black) and what media sources they 
remediate. For a colour legend, see Table 5.

## Page 17

Toivanen et al.	
2143
Discussion
Our work shows that various styles of remediation take place in the hybrid media envi-
ronment, providing a nuanced description about the relationship between countermedia 
and mainstream media. Our analysis shows that in the case of MV-lehti, approximately 
one-quarter of all content published in the countermedia is remediated from mainstream 
media through reframing the narrative. Beyond reframing, remediation took place 
through media criticism and using media as a source to support original media produc-
tion. Based on the significant content adapted and reframed from mainstream media, our 
work provides empirical support to the increasing discussion on the challenges of the 
post-truth era or fake news (Bennett and Livingston, 2018; Farkas and Schou, 2018; 
Habgood-Coote, 2018; Tandoc et al., 2018). We observed that a significant proportion of 
countermedia articles are highly opinionated pieces that comment on current events.
Based on these results, we argue that countermedia should be examined as an integral 
part of the hybrid media environment. In the hybrid media environment, traditional 
media and new media practices intertwine and co-develop (Chadwick, 2013), the roles 
of consumers and producers become blurred and intention behind content is hard or 
impossible to detect. Therefore, countermedia are not in an isolated world. Countermedia 
are a part of this hybridisation process, and they make use of the affordances of digital 
technology in developing their practices. In the context of Finland, rather than producing 
their own content or simply fabricating lies, the countermedia circulate and remediate 
mainstream content in different ways, criticising and reframing their content in the pro-
cess. There are differences between different countermedia outlets in how these practices 
are implemented. For example, we found that 35% of references in countermedia outlet 
Kansalainen were to international media, while the same number was 2% in Finnleaks. 
Similarly, we showed that MV-media applies different remediation styles for different 
national media outlets.
Beyond observations on countermedia, we suggest that thinking about remediation, 
understood broadly as a process where media build on existing media, supports the anal-
ysis of the hybrid media environment. Our experiences show that focus on remediation 
provides a clearer perspective on the relationship between different media outlets as well 
as similarities and differences between them. Using remediation as a lens allowed us to 
discuss actors, sources and content involved and thus position the countermedia into the 
hybrid media environment.
Countermedia in context
Our analysis highlights three contextualisations for countermedia. First, countermedia 
are a part of the wider media context and acts within it; second, countermedia take dif-
ferent operational approaches depending on contextual factors; and finally, understand-
ing audiences and their perceptions of the hybrid media environment may help to move 
the research field further.
Our work suggests that studying countermedia practices in relation to other media 
outlets increases understanding of the processes at play in the hybrid media environment. 
We showed that countermedia outlets remediate mainstream media outlets differently. 

## Page 18

2144	
new media & society 24(9)
We demonstrated a clear division: the national broadcaster YLE and the largest national 
daily Helsingin Sanomat gain most attention and are criticised more heavily than other 
outlets in countermedia. Evening papers – the yellow press in Finland – get more lenient 
treatment. We believe that this finding relates to the populist communication strategies 
(de Vreese et al., 2018) that the yellow press typically employs. These strategies include 
invoking elite criticism, claiming to be the voice of ‘the people’ and stirring up affective 
reactions towards ‘outsiders’ – usually immigrants. These strategies align with the inter-
ests of the countermedia observed here, which may explain the unison between counter-
media and the yellow press.
Our research cannot explicate why countermedia use specific remediation styles. Why 
do these outlets depend on the mainstream media that they seek to critique? All five stud-
ied countermedia sites significantly utilised links to mainstream media in their content. 
Based on this, we are drawn to suggest that the remediation of mainstream media content 
is a shared structural issue. Obviously, remediating media content is a resource-effective 
solution. Previous research has indicated that a lack of resources can lead to this kind of 
media commentary (Boyd-Barrett, 2007). However, this does not explain why counterme-
dia sites directly reference their sources, sometimes as explicitly as writing ‘Sources’ at 
the end of the stories. Considering journalism studies (Ballinger, 2011; De Maeyer, 2012; 
De Maeyer and Holton, 2016; Mourão and Robertson, 2019; Ryfe et al., 2016), this mech-
anism might be used to increase legitimacy and credibility. One of the reasons why this 
referencing was visible in our data could be the high-level trust that Finns have for main-
stream media (Newman et al., 2017), making the professional journalist media an impor-
tant point of reference and legitimating force. Beyond such media environmental 
characteristics, affordances available on the Internet make it easier to explicate relation-
ships between countermedia and mainstream media. Affordances of hyperlinks, for 
instance, allow drawing connections between content and organisations and can strengthen 
transparency and contribute to building trust in what is being presented. Hyperlinks are 
not novel, but their use in journalistic media is rare for commercial reasons: Hyperlinks 
can direct users away from the site to potential competitors’ pages. In the case of counter-
media, usually produced by volunteers, enthusiasts or activists, such concerns are not as 
prominent. To clarify these assumptions, more cross-national research is required into the 
operation and remediation practices of countermedia.
Finally, countermedia outlets can be interpreted as kind of parasites in the hybrid 
media environment, living on mainstream media and their outputs. This interpretation 
gains support from the fact that some of these countermedia outlets have been sentenced 
in court for infringements of mainstream media copyrights. However, this interpretation 
also needs some caution as countermedia in Finland focus mainly on challenging the 
mainstream media through reframing the mainstream media discourse or directly criti-
cising them rather than simply plagiarising the news pieces as such. To increase the 
understanding of the impacts of countermedia, we would need more research on how 
well users of countermedia recognise the political drivers of countermedia reporting.
Based on our qualitative work, we argue that the agenda is hardly hidden and instead 
often in bold in the first paragraph of the story. Thus, traditional audience research can 
help to further contextualise countermedia. Examining how audiences process counter-
media stories in relation to the development of their opinions would seem to be a 

## Page 19

Toivanen et al.	
2145
beneficial research direction. This line of thought highlights the critical role that media 
literacy has in the hybrid media environment, where various actors and motives can eas-
ily publish content that may appear like journalistic news. There is also a grave need for 
increasing understanding of the overall functioning logics of the hybrid media environ-
ment and the relationship between mainstream media, countermedia and social media, 
where provocative and affective content gain wide circulation and remediation with 
known societal ramifications. Issues of potential manipulation should also be recognised 
by all media users.
Remediation as a perspective
Using remediation as a guiding lens, we showed that countermedia are a very integral 
part of the hybrid media environment and a part of an evolving ecosystem where differ-
ent actors are in constant interaction.
Historically, the concept of remediation has been used to understand how new media 
formats replicate and build on more traditional media formats, explicating the materiality 
of media: looking at a photo of the Mona Lisa through digital display means that the 
screen remediates the photo of the painting (Bolter and Grusin, 1998). More signifi-
cantly, these ideas have been used to understand and examine how digital media formats 
could imitate their non-digital counterparts. We expand the concept significantly to focus 
not on format (‘how’) but on content (‘what’) and actors (‘who’) to make remediation 
relevant for the study of the hybrid media environment.
Various theories exist on how we should study the relationship between a medium 
in relation to the wider media ecosystem. There are also various methodological 
approaches to explain how media use content and ideas produced and published by 
other media. These theories, however, are limited in their scope. For example, interme-
dia agenda-setting research focuses on the flow of agendas between different media. 
Thus, the intermedia agenda-setting theory does not capture the idea of reframing, 
which provides a more relevant contribution in the context of the hybrid media envi-
ronment than observing a flow of salient agenda issues. The challenge that media and 
communication research face relates to the diversity of changes ongoing in the hybrid 
media environment (which are characterised differently across scholarship, for exam-
ple, Chadwick, 2013; Jenkins, 2006; Kraidy, 2005; Latour et al., 1993; Peterson, 2005; 
Sumiala et al., 2018). In these cases, the umbrella term of remediation may provide 
freedom for sociological imagination in what is studied and how most relevant obser-
vations can be described. We used remediation to provide a unified perspective to 
versatile methodological concepts, such as intermedia agenda setting, framing pro-
cesses and hyperlink networks.
One motivation for such conceptual work was to ensure theoretical alignment of our 
work, which is often missing from emerging communication technology research (Borah, 
2017). Revisiting older conceptualisations such as remediation can help to improve how 
we approach novel media phenomena. The benefit of these types of conceptualisations is 
their openness to different research directions within the larger framework. This can help 
to reflect and study current translations taking place but also position the changes in a 
historical and theoretical context.

## Page 20

2146	
new media & society 24(9)
Limitations and future work
There are factors that limit the generalisation and reliability of this work. Most impor-
tantly, this study focuses on a single country. Therefore, the empirical results may not be 
directly applicable to other countries. They do provide opportunities for comparison. 
Second, this research uses many computational analysis techniques. While we have used 
rigour with the analysis and can report sufficient reliability, the best practises of using 
these methods are still emerging within our communities.
We suggest two themes that may offer fertile ground for future research. First, our 
analysis of remediation opens a fresh perspective for intermedia agenda-setting research: 
the analysis of reframing. Detailed analysis of this sort from the standpoint of reframing 
the stories should provide more detailed understanding of the relationships among differ-
ent media outlets. Second, while we have studied the citation practises, we do not yet 
know why such practises have emerged on these sites. Further qualitative research (e.g. 
involving interviews with writers) may help us understand the reasoning behind such 
practises. The answers to these questions will tell us more about the position of counter-
media in the hybrid media environment.
Conclusion
Our work suggests remediation as a lens into the hybrid media environment. Remediation 
refers to mediating content that has already been mediated once. During remediation, 
choices on how the content is remediated and whose content was remediated can be 
made. We applied the concept of remediation into examining countermedia content in 
Finland. With this focus, we have highlighted how the concept of remediation helps to 
examine various forms of hybridity and how research on various alternative media for-
mats (such as countermedia) has in many ways taken place in a void. We have expanded 
analysis of countermedia to a non-American context, where trust in traditional media 
outlets has been and still is relatively high.
We show that countermedia do not exist in a void, but through remediation, they inter-
act with mainstream media sources and are an integral part of the hybrid media environ-
ment. Our analysis shows that for most studied sites, over one-quarter of published articles 
were remediated from mainstream media sources, such as public broadcasting news or 
commercial media outlets. Qualitative analysis observed three different styles of remedia-
tion: media criticism, where the original story was supplemented with a media critical 
frame; story-level copying, where the remediation aimed to reframe the news story; and 
development of an alternative narrative using traditional media sources as references. Of 
these, the most common strategy was story-level copying. Furthermore, we observed vari-
ety across the countermedia sites on the mainstream media sources they remediated. 
These results demonstrate how hybridity takes place not only in the intertwined develop-
ment of practises and formats between social media and legacy media but also through 
remediation where media production includes how media are consumed and circulated.
Through the concept of remediation, we analysed both the content and the sources being 
circulated without aligning to a specific conceptualisation about interactions between media, 
such as the intermedia agenda-setting theory. This may provide further scholarship a starting 

## Page 21

Toivanen et al.	
2147
point for additional investigation, where the core idea is that one medium is presenting con-
tent that has already been mediated by another medium. This approach contributes to further 
increasing the understanding on the dynamics of the hybrid media environment.
Our results contribute to the wider debate of the post-truth era by challenging some of 
its assumptions. Politically oriented countermedia are an important component of chal-
lenging legitimate epistemic institutions such as journalism, but our results show this 
challenge takes place mainly as remediation of mainstream media outlets. It seems that in 
Finland, the operation of countermedia is not based on making up dis- or misinformative 
content but rather on reframing existing media discussions. Therefore, instead of seeking 
to categorise individual stories as ‘true’ or ‘untrue’ (as done e.g. Lazer et al., 2018), it 
would seem appropriate to improve media literacy skills to help readers understand vari-
ous motivations behind framing and reframing processes on different platforms and 
increasing the ability to understand the wider context of the hybrid media environment.
Funding
The author(s) disclosed receipt of the following financial support for the research, authorship, and/
or publication of this article: This article has been supported by Academy of Finland projects 
326642 and 329343 and the Media Industry Research Foundation of Finland.
ORCID iD
Matti Nelimarkka 
 https://orcid.org/0000-0001-9867-692X
Notes
1.	
We opt to use the term countermedia hereafter to discuss our case to avoid the political nature 
of fake news terminology (as discussed by Farkas and Schou, 2018; Habgood-Coote, 2018). 
Originally, the concepts of countermedia and alternative media were used to refer to grassroots, 
mostly progressive media of social movements aiming at diversity of opinions and strengthen-
ing the voice of the oppressed in the wider public sphere (c.f. Armstrong, 1981; Hájek and 
Carpentier, 2015; Hamilton, 2000). Much of the literature discussing alternative media focuses 
on this progressive trend (Couldry and Curran, 2003; Dagron, 2004; Downey and Fenton, 2003; 
Downing, 2001; Kristoffer, 2018, 2019). For about a decade, we nevertheless have seen that 
not all ‘alternative voices’ wish to support democracy, and there are still both technological and 
social restrictions to keep some people without a voice in the media system (Couldry, 2010). 
While such outlets still exist, today alternative media have become countermedia and co-opted 
to mean predominantly right-wing populist efforts to contort facts in the public debate to under-
mine public institutions (Lazer et al., 2018; Pyrhönen and Bauvois, 2019).
2.	
Our choice to limit the analysis to only one medium was driven by serious concerns expressed 
about the generalisation of classification tools across contexts (see, among others, Hoffman 
et al., 2017; Yu et al., 2008). In this case, each media outlet could be seen as a separate 
context, thus limiting potential use of automated processes for data analysis. In addition, 
developing a classifier that would work across different outlets would be difficult as machine-
learning methods are not easily fit to work on such heterogenic data. As MV-media clearly 
dominates our data (see Table 1), this choice covers most countermedia in Finland.

## Page 22

2148	
new media & society 24(9)
References
Allcott H and Gentzkow M (2017) Social media and fake news in the 2016 Election. Journal of 
Economic Perspectives 31(2): 211–236.
Armstrong D (1981) A Trumpet to Arms: Alternative Media in America. Boston, MA: South End 
Press.
Ballinger DR (2011) Conspiratoria – The Internet and the Logic of Conspiracy Theory. PhD 
Thesis, Hamilton. Available at: https://hdl.handle.net/10289/5786
Bell A (1991) The Language of News Media. Hoboken, NJ: Blackwell Publishing.
Bennett WL and Livingston S (2018) The disinformation order: Disruptive communication and 
the decline of democratic institutions. European Journal of Communication 33(2): 122–139.
Bolter JD and Grusin R (1998) Remediation: Understanding New Media. Cambridge, MA: MIT 
Press.
Borah P (2017) Emerging communication technology research: Theoretical and methodological 
variables in the last 16 years and future directions. New Media & Society 19(4): 616–636.
Boyd-Barrett O (2007) Alternative reframing of mainstream media frames. In: Thussu DK (ed) 
Media on the Move: Global Flow and Contra-flow. New York: Routledge, pp. 178–194.
Breiman L (2001) Random forests. Machine Learning 45(1): 5–32.
Bro P and Wallberg F (2015) Gatekeeping in a digital era: Principles, practices and technological 
platforms. Journalism Practice 9(1): 92–105.
Burscher B, Odijk D, Vliegenthart R, et al. (2014) Teaching the computer to code frames in news: 
Comparing two supervised machine learning approaches to frame analysis. Communication 
Methods and Measures 8(3): 190–206.
Carlson M (2018) Fake news as an informational moral panic: The symbolic deviancy of social 
media during the 2016 US presidential election. Information Communication and Society 
23(3): 374–338.
Carragee KM and Roefs W (2004) The neglect of power in recent framing research. Journal of 
Communication 54(2): 214–233.
Castells M (2011) The Rise of the Network Society, vol. 12. Hoboken, NJ: John Wiley & Sons.
Chadwick A (2013) The Hybrid Media System: Politics and Power. Oxford: Oxford University 
Press.
Chouliaraki L (2015) Digital witnessing in conflict zones: The politics of remediation. Information, 
Communication & Society 18(11): 1362–1377.
Ciampaglia GL (2017) Fighting fake news: a role for computational social science in the fight 
against digital misinformation. Journal of Computational Social Science 1(1): 147–153.
Couldry N (2010) Why Voice Matters: Culture and Politics after Neoliberalism. New York: SAGE.
Couldry N and Curran JT (2003) Contesting Media Power: Alternative Media in a Networked 
World. Lanham, MD: Rowman & Littlefield Publishers.
Dagron AG (2004) The long and winding road of alternative media. In: Downing JDH, McQuail 
D, Schlesinger P, et al. (eds) The SAGE Handbook of Media Studies. New York: SAGE, pp. 
41–64.
De Maeyer J (2012) The journalistic hyperlink: Prescriptive discourses about linking in online 
news. Journalism Practice 6(5–6): 692–701.
De Maeyer J and Holton AE (2016) Why linking matters: A metajournalistic discourse analysis. 
Journalism 17(6): 776–794.
de Vreese CH, Esser F, Aalberg T, et al. (2018) Populism as an expression of political communica-
tion content and style: A new perspective. The International Journal of Press/politics 23(4): 
423–438.

## Page 23

Toivanen et al.	
2149
Downey J and Fenton N (2003) New media, counter publicity and the public sphere. New Media 
& Society 5(2): 185–202.
Downing J (2001) Radical Media: Rebellious Communication and Social Movements. New York: 
SAGE.
Duffy A, Tandoc EC and Ling R (2017) Frankenstein journalism. Information Communication 
and Society 4462(10): 1–15.
Einstein M (2016) Black Ops Advertising: Native Ads, Content Marketing, and the Covert World 
of the Digital Sell. New York: OR Books.
Entman RM (1993) Framing: Toward Clarification of a Fractured Paradigm. Journal of 
Communication 43(4): 51–58.
Farkas J and Schou J (2018) Fake news as a floating signifier: Hegemony, antagonism, and the 
politics of falsehood. Javnost 25(3): 298–314.
Farkas J and Schou J (2019) Post-truth, Fake News and Democracy; Mapping the Politics of 
Falsehood. Boca Raton, FL: CRC Press.
Fleiss JL, Levin B and Paik MC (2013) Statistical Methods for Rates and Proportions. Hoboken, 
NJ: John Wiley & Sons.
Gamson WA (1989) Media discourse and public opinion on nuclear power: A constructionist 
approach. American Journal of Sociology 95(1): 1–37.
Greussing E and Boomgaarden HG (2017) Shifting the refugee narrative? An automated frame 
analysis of Europe’s 2015 refugee crisis. Journal of Ethnic and Migration Studies 43(11): 
1749–1774.
Guo L and Vargo C (2018) ‘Fake News’ and emerging online media ecosystem: An integrated 
intermedia agenda-setting analysis of the 2016 U.S. Presidential Election. Communication 
Research 47: 178–200.
Habgood-Coote J (2018) Stop talking about fake news!. Inquiry 62(9–10): 1033–1065. Available 
at: https://www.tandfonline.com/doi/full/10.1080/0020174X.2018.1508363
Hájek R and Carpentier N (2015) Alternative mainstream media in the Czech Republic: Beyond 
the dichotomy of alterative and mainstream media. Continuum 29(3): 365–382.
Hallin D, Mancini P, Bennett W, et al. (2004) Comparing Media Systems: Three Models of Media 
and Politics (Communication, Society and Politics). Cambridge: Cambridge University Press.
Hamilton J (2000) Alternative media: Conceptual difficulties, critical possibilities. Journal of 
Communication Inquiry 24(4): 357–378.
Hellsten I, Dawson J and Leydesdorff L (2010) Implicit media frames: Automated analysis of 
public debate on artificial sweeteners. Public Understanding of Science 19(5): 590–608.
Himelboim I (2010) The international network structure of news media: An analysis of hyperlinks 
usage in news web sites. Journal of Broadcasting and Electronic Media 54(3): 373–390.
Ho TK (1995) Random decision forests. In: Proceedings of the third international conference on 
document analysis and recognition, vol. 1, Montreal, QC, Canada, 14–16 August, p. 278. 
New York: IEEE.
Hoffman ER, McDonald DW and Zachry M (2017) Evaluating a Computational Approach to 
Labeling Politeness. Proceedings of the ACM on Human-computer Interaction 1(CSCW): 
1–14.
Hopkins D and King G (2010) A method of automated nonparametric content analysis for social 
science. American Journal of Political Science 54(1): 229–247.
Humprecht E (2018) Where ‘fake news’ flourishes: a comparison across four Western democra-
cies. Information Communication and Society 22(13): 1973–1988.
Hutchby I (2001) Technologies, Texts and Affordances. Sociology 35(2): 441–456.
Jenkins H (2006) Convergence Culture: Where Old and New Media Collide. New York: New 
York University Press. Available at: https://books.google.fi/books?id=RlRVNikT06YC

## Page 24

2150	
new media & society 24(9)
Jones KS (1972) A statistical interpretation of term specificity and its application in retrieval. 
Journal of Documentation 28: 11–21.
Karlsson M, Clerwall C and Örnebring H (2015) Hyperlinking practices in Swedish online news 
2007–2013: the rise, fall, and stagnation of hyperlinking as a journalistic tool. Information, 
Communication & Society 18(7): 847–863.
Kirchner J and Reuter C (2020) Countering fake news: A comparison of possible solutions 
regarding user acceptance and effectiveness. Proceedings of the ACM on Human-computer 
Interaction 4(CSCW2): 1–27.
Kraidy M (2005) Hybridity, or the Cultural Logic of Globalization (Knowledge unlatched). 
Philadelphia, PA: Temple University Press. Available at: https://books.google.fi/
books?id=3Ms7azOI8UgC
Kristoffer H (2018) Alternative media and the notion of anti-systemness: Towards an analytical 
framework. Media and Communication 6: 49–57.
Kristoffer H (2019) Right-wing Alternative Media. New York: Routledge.
Latour B, Porter C and Press HU (1993) We Have Never Been Modern. Cambridge, MA: Harvard 
University Press.
Lazer DMJ, Baum MA, Benkler Y, et al. (2018) The science of fake news. Science 359(6380): 
1094–1096.
Liaw A and Wiener M (2002) Classification and regression by randomForest. R News 2(December): 
18–22.
Lichtenwalter RN, Lussier JT and Chawla NV (2010) New perspectives and methods in link pre-
diction. In: Proceedings of the 16th ACM SIGKDD international conference on knowledge 
discovery and data mining KDD ’10, Beijing, China, 12–16 August.
Maier D, Waldherr A, Miltner ä PJ, et al. (2018) Exploring Issues in a Networked Public Sphere. 
Social Science Computer Review 36(1): 3–20.
Mallapragada M (2010) Desktop deities: Hindu temples, online cultures and the politics of reme-
diation. South Asian Popular Culture 8(2): 109–121.
Meraz S and Papacharissi Z (2016) Networked framing and gatekeeping. In: Witschge T, Anderson 
CW, Domingo D, et al. (eds) The SAGE Handbook of Digital Journalism. New York: SAGE, 
pp. 950–112.
Miller MM (1997) Frame mapping and analysis of news coverage of contentious issues. Social 
Science Computer Review 15(4): 367–378.
Mourão RR and Robertson CT (2019) Fake news as discursive integration: An analysis of sites 
that publish false, misleading, hyperpartisan and sensational information. Journalism Studies 
20: 2077–2095.
Nelimarkka M, Laaksonen SM and Semaan B (2018) Social media is polarized, social media 
is polarized: Towards a new design agenda for mitigating polarization. In: Proceedings of 
the 2018 on Designing interactive systems conference 2018 – DIS’18, Hong Kong, China, 
9–13 June. Available at: https://www.researchgate.net/profile/Matti_Nelimarkka/publica-
tion/324079404_Social_Media_Is_Polarized_Social_Media_Is_Polarized_Towards_a_
New_Design_Agenda_for_Mitigating_Polarization/links/5abc8060a6fdcccda6561b65/
Social-Media-Is-Polarized-Social-Media-I
Nelimarkka M, Rancy JP, Grygiel J, et al. (2019) (Re)Design to mitigate political polarization. 
Proceedings of the ACM on Human-computer Interaction 3(CSCW): 141.
Nelson JL and Taneja H (2018) The small, disloyal fake news audience: The role of audience 
availability in fake news consumption. New Media and Society 20: 3720–3737.
Newman N, Fletcher R, Kalogeropoulos A, et al. (2017) Reuters institute digital news report 2017. 
Digital Journalism 1(2): 286–287. Available at: http://www.tandfonline.com/doi/abs/10.108

## Page 25

Toivanen et al.	
2151
Nicholls T and Culpepper PD (2020) Computational identification of media frames: Strengths, 
weaknesses, and opportunities. Political Communication. Epub ahead of print 18 September 
2020. DOI: 10.1080/10584609.2020.1812777.
Nieminen T (2018) Ilja Janitskin loi ja hylkäsi MV-lehden, ja nyt hän kääntää selkänsä sen kan-
nattajille – ‘Olen saanut tarpeekseni isänmaallisten skenestä, siitä pelleilystä’. Available at: 
https://www.hs.fi/sunnuntai/art-2000005569875.html
Noppari E and Hiltunen I (2017) ‘Only an idiot would search for objective truth’: Populist coun-
ter media from the perspective of audience studies. In: Paper presented at Media Point 
Conference, Prague, Chech Republic, 11 November 2017.
Noppari E, Hiltunen I and Ahva L (2020) User profiles for populist counter-media websites in 
Finland. Journal of Alternative & Community Media 4(1): 23–37.
Ojala M, Pantti M and Laaksonen SM (2018) Networked publics as agents of accountability: 
Online interactions between citizens, the media and immigration officials during the European 
refugee crisis. New Media & Society 21(2): 279–297.
Olson RS (2018) What to expect from AutoML software. Available at: http://epistasislab.github.
io/tpot/using/
Olson RS, Urbanowicz RJ, Andrews PC, et  al. (2016) Automating Biomedical Data Science 
Through Tree-Based Pipeline Optimization. In: 19th European Conference, Evoapplications 
2016, Porto, 30 March–1 April.
Palonen E (2017) Finland. European Journal of Political Research Political Data Yearbook 56(1): 
92–98.
Papacharissi Z (2015) Affective Publics: Sentiment, Technology, and Politics (Oxford studies in 
digital politics). Oxford: Oxford University Press.
Pashakhin S (2016) Topic modeling for frame analysis of news media. Available at: https://linis.
hse.ru/data/2017/08/25/1174061267/Pas.pdf
Peterson M (2005) Anthropology & Mass Communication: Media and Myth in the New Millennium. 
New York: Berghahn Books.
Pyrhönen N and Bauvois G (2019a) Conspiracies beyond fake news. Producing reinformation on 
presidential elections in the transnational hybrid media system. Sociological Inquiry:. 1–27 
DOI.
Robertson S (2004) Understanding inverse document frequency: On theoretical arguments for 
IDF. Journal of Documentation 60(5): 503–520.
Rogers R (2017) Digital methods for cross-platform analysis. In: Burgess J, Marwick A and Poell 
T (eds) The SAGE Handbook of Social Media. New York: SAGE, pp. 91–110.
Rogstad I (2016) Is Twitter just rehashing? Intermedia agenda setting between Twitter and main-
stream media. Journal of Information Technology & Politics 13(2): 142–158.
Ryfe D, Mensing D and Kelley R (2016) What is the meaning of a news link? Digital Journalism 
4(1): 41–54.
Silverman C (2016) This analysis shows how viral fake election news stories outperformed real 
news on Facebook. Available at: https://connections-qj.org/article/analysis-shows-how-viral-
fake-election-news-stories-outperformed-real-news-facebook
Su Y and Borah P (2019) Who is the agenda setter? Examining the intermedia agenda-setting 
effect between Twitter and newspapers. Journal of Information Technology and Politics 
16(3): 236–249.
Sumiala J, Valaskivi K, Tikka M, et al. (2018) Hybrid Media Events: The Charlie Hebdo Attacks 
and the Global Circulation of Terrorist Violence. Bingley: Emerald Publishing.
Tandoc EC, Lim ZW and Ling R (2018) Defining ‘Fake News’: A typology of scholarly defini-
tions. Digital Journalism 6(2): 137–153.

## Page 26

2152	
new media & society 24(9)
Valaskivi K, Rantasila A, Tanaka M, et al. (2019) Traces of Fukushima: Global Events, Networked 
Media and Circulating Emotion. London: Palgrave Macmillan.
Vargo CJ, Guo L and Amazeen MA (2018) The agenda-setting power of fake news: A big data 
analysis of the online media landscape from 2014 to 2016. New Media & Society 20(5): 
2028–2049.
Vehkoo J (2016) Valheenpaljastaja: Varoituslista valemedioista – älä luota näihin sivustoihin. 
Available at: https://yle.fi/aihe/artikkeli/2016/09/16/valheenpaljastaja-varoituslista-valeme-
dioista-ala-luota-naihin-sivustoihin
Waisbord S (2018) Truth is What Happens to News: On journalism, fake news, and post-truth. 
Journalism Studies 19(13): 1866–1878.
Weng L, Menczer F and Ahn YY (2013) Virality Prediction and Community Structure in Social 
Networks. Scientific Reports 3: 2522. Available at: https://www.nature.com/articles/
srep02522
Ylä-Anttila T, Bauvois G and Pyrhönen N (2019) Politicization of migration in the countermedia 
style: A computational and qualitative analysis of populist discourse. Discourse, Context & 
Media 32: 100326.
Ylä-Anttila T (2018) Populist knowledge: ‘Post-truth’ repertoires of contesting epistemic authori-
ties. European Journal of Cultural and Political Sociology 5(4): 356–388.
Yu B, Kaufmann S and Diermeier D (2008) Classifying Party Affiliation from Political Speech. 
Journal of Information Technology & Politics 5(1): 33–48.
Author biographies
Pihla Toivanen is a doctoral candidate in language technology at University of Helsinki. In her 
thesis, she is focusing on developing computational methods to assist qualitative studies. Her 
research interests also include disinformation, countermedia and conspiracy theories in hybrid 
media events.
Matti Nelimarkka is a university lecturer of computational social science at the University of 
Helsinki and a visiting scholar at the Department of Computer Science, Aalto University. His 
research focuses on the intersections of politics and technology as well as use of novel digital and 
computational methods in social sciences. He currently leads projects involved in validity and 
practices of computational social science and political ideology in technology systems.
Katja Valaskivi is associate professor at the University of Helsinki where she teaches on media, 
religion and societal change. Her research focuses on circulation of ideas, meanings and belief 
systems in the contemporary media environment. She currently heads research projects on meth-
odological development for studying hybrid media events of terrorist violence, conspiracy narra-
tives as well as circulation of extremism in the dark web and beyond.
