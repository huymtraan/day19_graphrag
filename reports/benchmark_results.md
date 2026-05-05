# Basic Benchmark Results

This basic benchmark compares TF-IDF Flat RAG retrieval with graph facts extracted for GraphRAG.
Grades are heuristic and should be manually reviewed before final presentation.

| ID | Question | Flat RAG | GraphRAG | Graph Facts |
| --- | --- | --- | --- | --- |
| q01 | Which five firms are most commonly denoted by Big Tech? | likely_correct | likely_correct | 8 |
| q02 | Which companies are part of the Big Five tech companies? | likely_correct | likely_correct | 8 |
| q03 | Which Big Tech company is the parent company of Google? | likely_correct | likely_correct | 8 |
| q04 | Which Google services are mentioned in the corpus? | likely_correct | likely_correct | 8 |
| q05 | Which companies are described as a digital advertising duopoly? | likely_correct | likely_correct | 8 |
| q06 | Which cloud platforms are compared in the corpus? | likely_correct | likely_correct | 8 |
| q07 | Which company reached a market capitalization of one trillion dollars in January 2020? | likely_correct | needs_review | 8 |
| q08 | Which Alphabet subsidiary launched robotaxi services? | likely_correct | likely_correct | 8 |
| q09 | Which company designs and sells the iPhone and Mac computers? | likely_correct | likely_correct | 8 |
| q10 | Which company operates AWS? | likely_correct | needs_review | 8 |
| q11 | Which company was founded by Steve Jobs and Steve Wozniak? | likely_correct | likely_correct | 8 |
| q12 | Which Apple product line replaced the Apple II series? | likely_correct | likely_correct | 8 |
| q13 | Which Apple leader returned to the company in the late 1990s? | likely_correct | likely_correct | 8 |
| q14 | Which Apple device is described as central to its later success? | likely_correct | likely_correct | 8 |
| q15 | Which companies dominated information technology in the late 20th century? | likely_correct | needs_review | 8 |
| q16 | Which company is associated with the App Store, iCloud, and Apple Music? | likely_correct | likely_correct | 8 |
| q17 | Which company is associated with Android? | likely_correct | likely_correct | 8 |
| q18 | Which company is associated with Sycamore and quantum supremacy? | likely_correct | likely_correct | 8 |
| q19 | Which companies are sometimes added to expanded Big Tech groupings? | likely_correct | needs_review | 8 |
| q20 | Which companies are associated with FAANG or Magnificent Seven style groupings? | likely_correct | likely_correct | 8 |

## q01. Which five firms are most commonly denoted by Big Tech?

Expected keywords: `Microsoft Apple Alphabet Google Amazon Meta`

Flat RAG result: Big Tech:Big_Tech::chunk_000 | Big Tech:Big_Tech::chunk_005 | Big Tech:Big_Tech::chunk_015

GraphRAG result: (Big Five)-[MILESTONE]->(2020) ; (Big Tech)-[CONTRIBUTES_TO]->(Environmental Impact) ; (Big Tech)-[COMPETES_WITH]->(Little Tech) ; (Amazon)-[CREATED_PRODUCT]->(Amazon Web Services) ; (Meta)-[GENERATES_REVENUE_FROM]->(advertising) ; (Nvidia)-[MILESTONE]->(most valuable publicly traded company) ; (BATX)-[COMPETES_WITH]->(Big Tech) ; (Alphabet)-[MARKET_SEGMENT]->(Big Tech)

## q02. Which companies are part of the Big Five tech companies?

Expected keywords: `Microsoft Apple Alphabet Amazon Meta`

Flat RAG result: Big Tech:Big_Tech::chunk_005 | Big Tech:Big_Tech::chunk_000 | Big Tech:Big_Tech::chunk_008

GraphRAG result: (Big Five)-[MILESTONE]->(2020) ; (Big Tech)-[INVESTS_IN]->(data centers) ; (Big Tech)-[INVESTS_IN]->(undersea cables) ; (Big Tech)-[INVESTS_IN]->(Data Centers) ; (Big Tech)-[INVESTS_IN]->(Undersea Cables) ; (Associated Press)-[REPORTED]->(mass surveillance technology) ; (Microsoft)-[PARTNER_OF]->(PRC law enforcement) ; (Nvidia)-[PARTNER_OF]->(PRC military)

## q03. Which Big Tech company is the parent company of Google?

Expected keywords: `Alphabet Google`

Flat RAG result: Big Tech:Big_Tech::chunk_000 | Big Tech:Big_Tech::chunk_005 | Big Tech:Big_Tech::chunk_008

GraphRAG result: (Alphabet)-[PARENT_COMPANY_OF]->(Google) ; (Alphabet)-[PARENT_COMPANY_OF]->(Google) ; (Associated Press)-[REPORTED]->(mass surveillance technology) ; (Apple Computer Company)-[PARENT_COMPANY_OF]->(Apple Inc.) ; (Apple)-[PARENT_COMPANY_OF]->(Apple III) ; (Apple)-[PARENT_COMPANY_OF]->(Macintosh) ; (Apple)-[PARENT_COMPANY_OF]->(Macintosh division) ; (Amazon)-[CREATED_PRODUCT]->(Amazon Web Services)

## q04. Which Google services are mentioned in the corpus?

Expected keywords: `Google Search YouTube Gmail Chrome Google Maps Android Google Drive Google Cloud`

Flat RAG result: History of Google:History_of_Google::chunk_007 | History of Google:History_of_Google::chunk_009 | History of Google:History_of_Google::chunk_013

GraphRAG result: (Alphabet)-[SUBSIDIARY_OF]->(Google) ; (Amazon Web Services)-[COMPETES_WITH]->(Microsoft Azure) ; (Amazon Web Services)-[COMPETES_WITH]->(Google Cloud Platform) ; (Amazon Web Services)-[COMPETES_WITH]->(Google Cloud Platform) ; (Alphabet)-[PARENT_COMPANY_OF]->(Google) ; (Google)-[OPERATES_SERVICE]->(Google Ads) ; (Google)-[OPERATES_SERVICE]->(Google Search) ; (Google)-[OPERATES_SERVICE]->(YouTube)

## q05. Which companies are described as a digital advertising duopoly?

Expected keywords: `Google Meta`

Flat RAG result: Big Tech:Big_Tech::chunk_001 | Big Tech:Big_Tech::chunk_000 | Big Tech:Big_Tech::chunk_018

GraphRAG result: (Google)-[MARKET_SEGMENT]->(Digital Advertising) ; (Google)-[OPERATES_SERVICE]->(Google Ads) ; (Meta)-[GENERATES_REVENUE_FROM]->(advertising) ; (Big Five)-[MILESTONE]->(2020) ; (Big Tech)-[INVESTS_IN]->(data centers) ; (Big Tech)-[INVESTS_IN]->(undersea cables) ; (Big Tech)-[INVESTS_IN]->(Data Centers) ; (Big Tech)-[INVESTS_IN]->(Undersea Cables)

## q06. Which cloud platforms are compared in the corpus?

Expected keywords: `Google Cloud Amazon Web Services Microsoft Azure`

Flat RAG result: List of mergers and acquisitions by Alphabet:List_of_mergers_and_acquisitions_by_Alphabet::chunk_010 | List of mergers and acquisitions by Alphabet:List_of_mergers_and_acquisitions_by_Alphabet::chunk_009 | Big Tech:Big_Tech::chunk_001

GraphRAG result: (Amazon)-[CREATED_PRODUCT]->(Amazon Web Services) ; (Amazon Web Services)-[COMPETES_WITH]->(Microsoft Azure) ; (Amazon Web Services)-[COMPETES_WITH]->(Google Cloud Platform) ; (Amazon Web Services)-[COMPETES_WITH]->(Microsoft Azure) ; (Amazon Web Services)-[COMPETES_WITH]->(Google Cloud Platform) ; (Big Tech)-[ACQUIRED]->(Open-source Software Infrastructure) ; (Big Tech)-[ACQUIRED]->(LLVM) ; (Big Tech)-[ACQUIRED]->(Linux Kernel)

## q07. Which company reached a market capitalization of one trillion dollars in January 2020?

Expected keywords: `Alphabet`

Flat RAG result: Big Tech:Big_Tech::chunk_001 | Big Tech:Big_Tech::chunk_002 | List of mergers and acquisitions by Microsoft:List_of_mergers_and_acquisitions_by_Microsoft::chunk_000

GraphRAG result: (Apple)-[MILESTONE]->($1 trillion market capitalization) ; (Nvidia)-[MILESTONE]->($1 trillion market capitalization) ; (Nvidia)-[REACHED_MILESTONE]->($1 trillion market capitalization) ; (Tesla)-[REACHED_MILESTONE]->($1 trillion market capitalization) ; (Tesla)-[DECLINED_IN]->($495 billion) ; (Tesla)-[SURPASSED]->($1 trillion valuation) ; (Apple Inc.)-[LOCATED_IN]->(Cupertino, California) ; (Apple)-[MARKET_SEGMENT]->(Technology)

## q08. Which Alphabet subsidiary launched robotaxi services?

Expected keywords: `Waymo Alphabet`

Flat RAG result: History of Google:History_of_Google::chunk_007 | Big Tech:Big_Tech::chunk_001 | History of Google:History_of_Google::chunk_008

GraphRAG result: (Alphabet)-[SUBSIDIARY_OF]->(Google) ; (Waymo)-[OPERATES_SERVICE]->(public robotaxi services) ; (Alphabet)-[PARENT_COMPANY_OF]->(Google) ; (Amazon)-[CREATED_PRODUCT]->(Amazon Web Services) ; (Nvidia)-[SURPASSED]->(Amazon) ; (Nvidia)-[SURPASSED]->(Alphabet) ; (Alphabet)-[PARENT_COMPANY_OF]->(Google) ; (Big Four)-[INCLUDES]->(Alphabet)

## q09. Which company designs and sells the iPhone and Mac computers?

Expected keywords: `Apple iPhone Mac`

Flat RAG result: History of Apple Inc.:History_of_Apple_Inc.::chunk_035 | History of Apple Inc.:History_of_Apple_Inc.::chunk_030 | History of Apple Inc.:History_of_Apple_Inc.::chunk_034

GraphRAG result: (Apple)-[CREATED_PRODUCT]->(iPhone) ; (Apple)-[PARENT_COMPANY_OF]->(Apple III) ; (Alphabet)-[PARENT_COMPANY_OF]->(Google) ; (Amazon)-[CREATED_PRODUCT]->(Amazon Web Services) ; (Apple)-[MILESTONE]->($1 trillion market capitalization) ; (Nvidia)-[MILESTONE]->(most valuable publicly traded company) ; (Tesla)-[SURPASSED]->($1 trillion valuation) ; (Alphabet)-[PARENT_COMPANY_OF]->(Google)

## q10. Which company operates AWS?

Expected keywords: `Amazon Web Services Amazon`

Flat RAG result: Big Tech:Big_Tech::chunk_001 | Big Tech:Big_Tech::chunk_002 | List of mergers and acquisitions by Alphabet:List_of_mergers_and_acquisitions_by_Alphabet::chunk_000

GraphRAG result: (Alphabet)-[PARENT_COMPANY_OF]->(Google) ; (Google)-[OPERATES_SERVICE]->(Google Ads) ; (Google)-[OPERATES_SERVICE]->(Google Search) ; (Google)-[OPERATES_SERVICE]->(YouTube) ; (Google)-[OPERATES_SERVICE]->(Gmail) ; (Google)-[OPERATES_SERVICE]->(Google Chrome) ; (Google)-[OPERATES_SERVICE]->(Google Maps) ; (Google)-[OPERATES_SERVICE]->(Android)

## q11. Which company was founded by Steve Jobs and Steve Wozniak?

Expected keywords: `Apple Steve Jobs Steve Wozniak`

Flat RAG result: History of Apple Inc.:History_of_Apple_Inc.::chunk_003 | History of Apple Inc.:History_of_Apple_Inc.::chunk_001 | History of Apple Inc.:History_of_Apple_Inc.::chunk_017

GraphRAG result: (Apple Computer Company)-[FOUNDED_BY]->(Steve Jobs) ; (Apple Computer Company)-[FOUNDED_BY]->(Steve Wozniak) ; (Apple Computer Company)-[FOUNDED_BY]->(Ronald Wayne) ; (Apple Inc.)-[FOUNDED_BY]->(Steve Jobs) ; (Apple Inc.)-[FOUNDED_BY]->(Steve Wozniak) ; (Apple Inc.)-[FOUNDED_BY]->(Ronald Wayne) ; (Apple)-[FOUNDED_BY]->(Steve Jobs) ; (Apple)-[FOUNDED_BY]->(Steve Jobs)

## q12. Which Apple product line replaced the Apple II series?

Expected keywords: `Macintosh Apple II`

Flat RAG result: History of Apple Inc.:History_of_Apple_Inc.::chunk_007 | History of Apple Inc.:History_of_Apple_Inc.::chunk_008 | History of Apple Inc.:History_of_Apple_Inc.::chunk_019

GraphRAG result: (Apple Inc.)-[CREATED_PRODUCT]->(iPhone) ; (Apple Inc.)-[CREATED_PRODUCT]->(iPad) ; (Apple Inc.)-[CREATED_PRODUCT]->(Mac) ; (Apple)-[CREATED_PRODUCT]->(iPhone) ; (Google)-[CREATED_PRODUCT]->(20% profit margins) ; (Wozniak's blue boxes)-[CREATED_PRODUCT]->(Apple) ; (Steve Wozniak)-[CREATED_PRODUCT]->(Apple I) ; (Apple Computer)-[CREATED_PRODUCT]->(Apple I)

## q13. Which Apple leader returned to the company in the late 1990s?

Expected keywords: `Steve Jobs Apple`

Flat RAG result: History of Apple Inc.:History_of_Apple_Inc.::chunk_000 | History of Apple Inc.:History_of_Apple_Inc.::chunk_019 | History of Apple Inc.:History_of_Apple_Inc.::chunk_008

GraphRAG result: (Apple)-[MILESTONE]->($1 trillion market capitalization) ; (Apple)-[FOUNDED_IN]->(1976) ; (Apple Inc.)-[LOCATED_IN]->(Cupertino, California) ; (Apple Inc.)-[ACQUIRED]->(NeXT) ; (Apple Computer Company)-[FOUNDED_BY]->(Steve Jobs) ; (Apple Computer Company)-[FOUNDED_BY]->(Steve Wozniak) ; (Apple Computer Company)-[FOUNDED_BY]->(Ronald Wayne) ; (Apple Computer Company)-[FOUNDED_IN]->(1976)

## q14. Which Apple device is described as central to its later success?

Expected keywords: `iPhone Apple`

Flat RAG result: History of Apple Inc.:History_of_Apple_Inc.::chunk_008 | History of Apple Inc.:History_of_Apple_Inc.::chunk_018 | History of Apple Inc.:History_of_Apple_Inc.::chunk_023

GraphRAG result: (VisiCalc)-[MARKET_SEGMENT]->(Small Businesses) ; (Apple)-[CREATED_PRODUCT]->(iPhone) ; (Apple)-[MILESTONE]->($1 trillion market capitalization) ; (Big Four)-[INCLUDES]->(Alphabet) ; (Big Four)-[INCLUDES]->(Amazon) ; (Big Four)-[INCLUDES]->(Apple) ; (Big Four)-[INCLUDES]->(Meta) ; (Apple)-[MARKET_SEGMENT]->(Big Tech)

## q15. Which companies dominated information technology in the late 20th century?

Expected keywords: `IBM Microsoft Apple`

Flat RAG result: Big Tech:Big_Tech::chunk_000 | Big Tech:Big_Tech::chunk_007 | Big Tech:Big_Tech::chunk_005

GraphRAG result: (Big Tech)-[MARKET_SEGMENT]->(Information Technology) ; (Associated Press)-[REPORTED]->(mass surveillance technology) ; (Nvidia)-[SURPASSED]->(Amazon) ; (Nvidia)-[SURPASSED]->(Alphabet) ; (Big Five)-[MILESTONE]->(2020) ; (Big Tech)-[INVESTS_IN]->(data centers) ; (Big Tech)-[INVESTS_IN]->(undersea cables) ; (Big Tech)-[INVESTS_IN]->(Data Centers)

## q16. Which company is associated with the App Store, iCloud, and Apple Music?

Expected keywords: `Apple App Store iCloud Apple Music`

Flat RAG result: History of Apple Inc.:History_of_Apple_Inc.::chunk_028 | History of Apple Inc.:History_of_Apple_Inc.::chunk_029 | History of Apple Inc.:History_of_Apple_Inc.::chunk_027

GraphRAG result: (Apple)-[PARENT_COMPANY_OF]->(Apple III) ; (Apple)-[MILESTONE]->($1 trillion market capitalization) ; (Apple)-[FOUNDED_IN]->(1976) ; (Apple)-[COMPETES_WITH]->(Xerox) ; (Google)-[PARTNER_OF]->(Apple) ; (Apple)-[CRITICIZED_BY]->(Alexei Navalny) ; (Associated Press)-[REPORTED]->(mass surveillance technology) ; (Big Tech)-[COMPETES_WITH]->(Little Tech)

## q17. Which company is associated with Android?

Expected keywords: `Google Android`

Flat RAG result: List of mergers and acquisitions by Alphabet:List_of_mergers_and_acquisitions_by_Alphabet::chunk_006 | List of mergers and acquisitions by Alphabet:List_of_mergers_and_acquisitions_by_Alphabet::chunk_008 | List of mergers and acquisitions by Alphabet:List_of_mergers_and_acquisitions_by_Alphabet::chunk_007

GraphRAG result: (Associated Press)-[REPORTED]->(mass surveillance technology) ; (Big Tech)-[COMPETES_WITH]->(Little Tech) ; (Apple)-[PARENT_COMPANY_OF]->(Apple III) ; (Alphabet)-[PARENT_COMPANY_OF]->(Google) ; (Google)-[OPERATES_SERVICE]->(Android) ; (Amazon)-[CREATED_PRODUCT]->(Amazon Web Services) ; (Apple)-[MILESTONE]->($1 trillion market capitalization) ; (Nvidia)-[MILESTONE]->(most valuable publicly traded company)

## q18. Which company is associated with Sycamore and quantum supremacy?

Expected keywords: `Google Sycamore`

Flat RAG result: Big Tech:Big_Tech::chunk_001 | List of mergers and acquisitions by Alphabet:List_of_mergers_and_acquisitions_by_Alphabet::chunk_011 | List of largest technology companies by revenue:List_of_largest_technology_companies_by_revenue::chunk_000

GraphRAG result: (Associated Press)-[REPORTED]->(mass surveillance technology) ; (Big Tech)-[COMPETES_WITH]->(Little Tech) ; (Apple)-[PARENT_COMPANY_OF]->(Apple III) ; (Alphabet)-[PARENT_COMPANY_OF]->(Google) ; (Amazon)-[CREATED_PRODUCT]->(Amazon Web Services) ; (Apple)-[MILESTONE]->($1 trillion market capitalization) ; (Nvidia)-[MILESTONE]->(most valuable publicly traded company) ; (Tesla)-[SURPASSED]->($1 trillion valuation)

## q19. Which companies are sometimes added to expanded Big Tech groupings?

Expected keywords: `Netflix Nvidia Tesla X Corp`

Flat RAG result: Big Tech:Big_Tech::chunk_000 | Big Tech:Big_Tech::chunk_005 | Big Tech:Big_Tech::chunk_008

GraphRAG result: (Big Tech)-[INVESTS_IN]->(data centers) ; (Big Tech)-[INVESTS_IN]->(undersea cables) ; (Big Tech)-[INVESTS_IN]->(Data Centers) ; (Big Tech)-[INVESTS_IN]->(Undersea Cables) ; (Big Tech)-[CONTRIBUTES_TO]->(Environmental Impact) ; (Associated Press)-[REPORTED]->(mass surveillance technology) ; (Big Tech)-[COMPETES_WITH]->(Little Tech) ; (Little Tech)-[INVESTS_IN]->(startup companies)

## q20. Which companies are associated with FAANG or Magnificent Seven style groupings?

Expected keywords: `Big Tech Netflix Nvidia Tesla`

Flat RAG result: Big Tech:Big_Tech::chunk_006 | Big Tech:Big_Tech::chunk_005 | Big Tech:Big_Tech::chunk_004

GraphRAG result: (Magnificent Seven)-[MARKET_SEGMENT]->(S&P 500) ; (Magnificent Seven)-[ACQUIRED]->(S&P 500) ; (Magnificent Seven)-[MARKET_SEGMENT]->(S&P 500) ; (Magnificent Seven)-[MARKET_SEGMENT]->(S&P 500) ; (Michael Hartnett)-[COINED]->(Magnificent Seven) ; (Associated Press)-[REPORTED]->(mass surveillance technology) ; (Microsoft)-[PARTNER_OF]->(PRC law enforcement) ; (Nvidia)-[PARTNER_OF]->(PRC military)
