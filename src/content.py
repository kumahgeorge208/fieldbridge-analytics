# -*- coding: utf-8 -*-
"""
FieldBridge Analytics website content.

Edit this file to change text, add projects or switch a project off.
Then run:  python3 build.py
The finished website is written to the  dist/  folder.
"""

# ---------------------------------------------------------------------------
# 1. Site settings. Change these before you go live.
# ---------------------------------------------------------------------------
SITE = {
    "name": "FieldBridge Analytics",
    # Live address. While the site is on GitHub Pages this is your GitHub Pages address.
    # When you buy a domain, change it to e.g. "https://fieldbridgeanalytics.com" and rebuild.
    "url": "https://kumahgeorge208.github.io/fieldbridge-analytics",
    "email": "kumahgeorge208@gmail.com",
    "phone": "+233 54 205 3653",
    "phone_raw": "233542053653",          # also used for WhatsApp
    "phone2": "+233 55 805 4489",
    "phone2_raw": "233558054489",
    "city": "Accra, Ghana",
    "linkedin": "https://www.linkedin.com/in/george-kumah-9324161b8",
    "github": "https://github.com/kumahgeorge208",
    "erpnext": "https://fieldbridge-analytics.duckdns.org",
    # Contact form: "formsubmit" works on GitHub Pages (free, no server needed).
    # Use "php" when you move to cPanel hosting that runs PHP (uses contact.php).
    "form": "formsubmit",
    "tagline": "From the plot to the dashboard.",
    "description": (
        "FieldBridge Analytics designs field surveys, builds data pipelines and delivers "
        "dashboards, ERP systems and websites for agriculture, development programmes and "
        "growing businesses in Ghana and West Africa."
    ),
    "year_founded": 2026,
}

# ---------------------------------------------------------------------------
# 2. Services
# ---------------------------------------------------------------------------
SERVICES = [
    {
        "slug": "research-surveys-mel",
        "name": "Research, surveys and MEL",
        "short": "Survey design, fieldwork and data quality for programmes that report to donors.",
        "intro": (
            "Good analysis starts with a good questionnaire and a field team that knows why "
            "each question matters. We design survey instruments, plan fieldwork, train "
            "enumerators and run the quality checks that make results hold up in front of "
            "management, auditors and funders."
        ),
        "deliverables": [
            "Questionnaire and digital form design in SurveyCTO, KoboCollect, ODK or Cropin",
            "Sampling plans and fieldwork schedules across districts and countries",
            "Enumerator recruitment, training and daily supervision",
            "Informed consent procedures in line with Ghana's Data Protection Act, 2012 (Act 843)",
            "Daily data quality checks: validation, duplicates, outliers and back checks",
            "Monitoring, evaluation and learning (MEL) frameworks and indicator tracking",
            "Baseline, midline, endline and supplier assessment reports",
        ],
        "tools": ["surveycto", "kobocollect", "odk", "cropin", "limesurvey", "qualtrics", "open-foris-arena", "stata", "spss", "jamovi", "r"],
        "for": "NGOs, donor funded programmes, research teams and agribusiness sustainability units.",
        "icon": "survey",
    },
    {
        "slug": "data-analytics-bi",
        "name": "Data analytics and business intelligence",
        "short": "Dashboards and analysis that management reads and acts on.",
        "intro": (
            "We turn operational and survey data into dashboards and reports that answer the "
            "questions management is really asking. That means clear KPIs, honest comparisons "
            "between seasons and targets, and statistical work where it adds value."
        ),
        "deliverables": [
            "Power BI, Looker Studio and Tableau dashboards",
            "Formula driven Excel management reports with KPI cards and charts",
            "Forecast against actual analysis for supply, production and sales",
            "Regression, time series and yield forecasting in R, Python, Stata and EViews",
            "Quality analysis by variety, area, season and supplier",
            "Report writing for senior management, head offices and donors",
        ],
        "tools": ["power-bi", "looker-studio", "tableau", "excel", "r", "python", "stata", "spss", "eviews", "jamovi", "sql"],
        "for": "Operations managers, finance teams, head offices and programme leads.",
        "icon": "chart",
    },
    {
        "slug": "data-engineering-automation",
        "name": "Data engineering and automation",
        "short": "Pipelines that bring scattered data together and keep reports up to date by themselves.",
        "intro": (
            "Most organisations we meet have data in five places and one person copying it "
            "together every week. We connect the sources, clean the data on the way in and "
            "automate the reports, alerts and emails that used to take hours."
        ),
        "deliverables": [
            "ETL and ELT pipelines from ERP, survey tools, GIS platforms and APIs",
            "Data cleaning rules: validation, deduplication and schema standardisation",
            "Automated weekly reports and scheduled email delivery",
            "SMS and notification systems built on Make.com and gateway APIs",
            "Google Apps Script automations and Google Sheets API integrations",
            "Excel templates that replace repeated daily sheets with one data sheet and one report",
        ],
        "tools": ["python", "pandas", "numpy", "sql", "mariadb", "rest-api", "google-apps-script", "google-sheets-api", "make", "textbee", "cropin-api", "sap-erp"],
        "for": "Teams who spend more time compiling reports than reading them.",
        "icon": "flow",
    },
    {
        "slug": "erp-systems",
        "name": "ERP systems with ERPNext",
        "short": "ERPNext and Frappe set up for farms, traders and service businesses.",
        "intro": (
            "ERPNext is a full open source ERP: accounts, stock, buying, selling, HR and "
            "projects. We deploy it on your own cloud server and extend it with custom Frappe "
            "modules for the parts of your business that standard software does not cover, "
            "such as farmer registration and crop cycles."
        ),
        "deliverables": [
            "ERPNext v15 deployment on Google Cloud or your own server",
            "Custom Frappe DocTypes, forms, workflows and automated reports",
            "Farmer registration, crop cycle and input usage modules",
            "Data migration from Excel and older systems",
            "User training, role permissions and handover documentation",
            "Hosting, backups, SSL and ongoing support",
        ],
        "tools": ["erpnext", "frappe", "python", "mariadb", "gcp", "linux", "nginx", "docker"],
        "for": "Agribusinesses, aggregators, traders and SMEs ready to move off spreadsheets.",
        "icon": "erp",
    },
    {
        "slug": "custom-software",
        "name": "Custom software for organisations",
        "short": "Systems built around how your organisation works, hosted online or installed on your own server.",
        "intro": (
            "When spreadsheets and off the shelf apps stop fitting, we build the system your "
            "team actually needs: a web portal for managers, an offline mobile app for the "
            "field, approvals, reports and exports to Excel. You choose where it runs. We can "
            "host it for you, publish it online on your own domain, or install it on a server "
            "in your office so it keeps working on your local network even without internet."
        ),
        "deliverables": [
            "Web portals and internal systems for managers and staff",
            "Offline first mobile apps for field officers that sync when the network returns",
            "Farmer, member, client, stock and loan management modules",
            "Approval workflows, role based access and audit trails",
            "Dashboards and one click exports to Excel and PDF",
            "Deployment on our cloud, online on your domain, or on your own local server",
            "Training, documentation, support and updates",
        ],
        "tools": ["python", "flask", "frappe", "javascript", "html-css", "mariadb", "sqlite", "google-apps-script", "docker", "linux"],
        "for": "Agribusinesses, NGOs, cooperatives, schools, clinics, churches and any organisation that values its data.",
        "icon": "app",
    },
    {
        "slug": "website-development",
        "name": "Website development",
        "short": "Professional websites and online stores at a fair price, built without WordPress.",
        "intro": (
            "Still running your business only on WhatsApp, Instagram or TikTok? A professional "
            "website makes you easier to find, easier to trust and easier to buy from. We "
            "design and build fast, secure, mobile friendly websites and online stores, connect "
            "your domain and business email, and show you how to update your own content."
        ),
        "deliverables": [
            "Business, organisation and portfolio websites",
            "Online stores on Bagisto (Laravel) with a visual editor",
            "Booking, enquiry and WhatsApp contact buttons",
            "Domain, hosting, SSL and business email setup",
            "Google Business Profile and basic search optimisation",
            "Careers, news and gallery pages you can update yourself",
        ],
        "tools": ["html-css", "javascript", "laravel", "bagisto", "laravel-herd", "widgetizer", "python", "github"],
        "for": "Small businesses, clinics, farms, churches, schools and NGOs that need a credible web presence.",
        "icon": "web",
    },
    {
        "slug": "cloud-devops",
        "name": "Cloud hosting and DevOps",
        "short": "Production servers that stay up, stay secure and renew their own certificates.",
        "intro": (
            "We set up and look after the servers behind your systems. Every deployment comes "
            "with HTTPS, automatic certificate renewal, a reverse proxy and version control, "
            "so you are not left with a fragile setup that only one person understands."
        ),
        "deliverables": [
            "Google Cloud Platform virtual machines and Ubuntu Linux servers",
            "Nginx reverse proxy and Docker containers",
            "SSL certificates with automated renewal",
            "Custom domains and DNS setup",
            "Git and GitHub version control and deployment",
            "Backups, monitoring and security hardening",
        ],
        "tools": ["gcp", "linux", "nginx", "docker", "ssl", "git", "github", "duckdns"],
        "for": "Organisations running ERPNext, web apps or data tools in production.",
        "icon": "cloud",
    },
    {
        "slug": "gis-geospatial",
        "name": "GIS and geospatial analysis",
        "short": "Plot mapping, land cover monitoring and maps that support field decisions.",
        "intro": (
            "Agriculture and natural resources happen in space. We map farm plots, monitor "
            "land cover from satellite imagery and combine location data with field and "
            "production records so you can see where the problems and opportunities are."
        ),
        "deliverables": [
            "Farm plot registration and boundary mapping",
            "Satellite monitoring with Google Earth Engine and Sentinel Hub",
            "Forest cover and land use change analysis",
            "Thematic maps for reports and proposals",
            "Linking GPS data with farmer and production databases",
        ],
        "tools": ["arcgis", "qgis", "earth-engine", "sentinel-hub"],
        "for": "Agribusinesses, conservation programmes and governance projects.",
        "icon": "map",
    },
    {
        "slug": "training-capacity-building",
        "name": "Training and capacity building",
        "short": "Practical training so your team can run the systems after we leave.",
        "intro": (
            "A system only works if people use it well. We train enumerators, extension "
            "officers, finance and agronomy teams with hands on sessions built around their "
            "own data and daily tasks."
        ),
        "deliverables": [
            "Enumerator and extension officer training on KoboCollect and Cropin",
            "Power BI and data interpretation training for non analysts",
            "Data quality and informed consent training",
            "ERPNext user training",
            "Short guides and checklists your team keeps",
        ],
        "tools": ["power-bi", "kobocollect", "cropin", "excel", "erpnext"],
        "for": "Field teams, finance, agronomy and sustainability staff.",
        "icon": "train",
    },
]

# ---------------------------------------------------------------------------
# 3. Industries
# ---------------------------------------------------------------------------
INDUSTRIES = [
    {
        "slug": "agriculture-agribusiness",
        "name": "Agriculture and agribusiness",
        "photo": "industry-agriculture.jpg", "fb": "map",
        "short": "Outgrower schemes, processors, exporters and farmer organisations.",
        "intro": (
            "We have spent years inside an export fruit supply chain, working with thousands "
            "of smallholder farmers across Ghana, Côte d'Ivoire and Burkina Faso. We know "
            "what forcing to harvest means, why Brix matters and how hard it is to keep farmer "
            "records clean across three countries."
        ),
        "problems": [
            "Farmer, plot and production records spread across apps, ERP and Excel",
            "Raw material quality problems with no clear view of the cause",
            "Supply forecasts that never get compared with what actually arrived",
            "Field officer visits that are hard to track and report on",
            "Certification and supplier assessments that donors and buyers ask for",
        ],
        "services": ["custom-software", "research-surveys-mel", "data-engineering-automation", "data-analytics-bi", "erp-systems", "gis-geospatial"],
    },
    {
        "slug": "ngos-development",
        "name": "NGOs and development programmes",
        "photo": "industry-ngo.jpg", "fb": "survey",
        "short": "Donor funded projects that need credible data and clear reporting.",
        "intro": (
            "Funders want evidence. We help programmes collect it properly, with consent, "
            "quality checks and analysis that can be traced back to the raw data, and then "
            "report it in a way that programme staff and donors both understand."
        ),
        "problems": [
            "MEL frameworks that exist on paper but not in the data",
            "Surveys with missing, duplicated or inconsistent records",
            "Indicator reports that take weeks to compile",
            "Teams that need training to use their own data",
        ],
        "services": ["research-surveys-mel", "data-analytics-bi", "custom-software", "training-capacity-building", "gis-geospatial"],
    },
    {
        "slug": "research-institutions",
        "name": "Research institutions",
        "photo": "industry-research.jpg", "fb": "chart",
        "short": "Field research, data management and quantitative analysis.",
        "intro": (
            "We have worked on national policy research on youth employment and hold a "
            "master's degree in social science data management. We support researchers with "
            "fieldwork, data management plans and rigorous analysis in R, Stata and Python."
        ),
        "problems": [
            "Fieldwork in several regions and languages",
            "Data management and confidentiality requirements",
            "Cleaning and documenting large survey datasets",
            "Econometric and time series analysis",
        ],
        "services": ["research-surveys-mel", "data-analytics-bi", "gis-geospatial"],
    },
    {
        "slug": "smes-community",
        "name": "SMEs and organisations",
        "photo": "industry-sme.jpg", "fb": "web",
        "short": "Websites, custom systems, ERP and reporting for businesses, churches, schools and associations.",
        "intro": (
            "Every organisation that values its data deserves reliable systems at a sensible "
            "cost. We build websites and online stores, custom systems hosted online or on "
            "your own server, automated finance and attendance reporting, and ERPNext when "
            "a business outgrows Excel."
        ),
        "problems": [
            "No website, or one that is slow and hard to update",
            "Selling online without a proper store",
            "Finance and attendance records kept by hand",
            "Branded receipts and documents that look unprofessional",
        ],
        "services": ["website-development", "custom-software", "erp-systems", "data-engineering-automation", "cloud-devops"],
    },
]

# ---------------------------------------------------------------------------
# 4. Tools and technology
# ---------------------------------------------------------------------------
TOOL_GROUPS = [
    ("Field data collection", ["surveycto", "kobocollect", "odk", "cropin", "limesurvey", "qualtrics", "open-foris-arena"]),
    ("Statistics and analysis", ["r", "stata", "spss", "eviews", "jamovi", "python", "excel"]),
    ("Dashboards and reporting", ["power-bi", "looker-studio", "tableau"]),
    ("Data engineering", ["sql", "mariadb", "pandas", "numpy", "rest-api", "sap-erp"]),
    ("Automation", ["google-apps-script", "google-sheets-api", "make", "textbee", "cropin-api"]),
    ("ERP", ["erpnext", "frappe"]),
    ("Web and software", ["flask", "javascript", "html-css", "sqlite", "laravel", "bagisto", "laravel-herd", "widgetizer"]),
    ("Cloud and DevOps", ["gcp", "linux", "nginx", "docker", "ssl", "duckdns", "git", "github"]),
    ("GIS and remote sensing", ["arcgis", "qgis", "earth-engine", "sentinel-hub"]),
]

TOOLS = {
    "surveycto": "SurveyCTO", "kobocollect": "KoboCollect", "odk": "ODK", "cropin": "Cropin",
    "limesurvey": "LimeSurvey", "qualtrics": "Qualtrics", "open-foris-arena": "Open Foris Arena",
    "r": "R", "stata": "Stata", "spss": "SPSS", "eviews": "EViews", "jamovi": "Jamovi", "python": "Python", "excel": "Advanced Excel",
    "power-bi": "Power BI", "looker-studio": "Looker Studio", "tableau": "Tableau",
    "sql": "SQL", "mariadb": "MariaDB", "pandas": "Pandas", "numpy": "NumPy",
    "rest-api": "REST APIs", "sap-erp": "SAP ERP",
    "google-apps-script": "Google Apps Script", "google-sheets-api": "Google Sheets API",
    "make": "Make.com", "textbee": "TextBee SMS", "cropin-api": "Cropin API",
    "erpnext": "ERPNext v15", "frappe": "Frappe Framework",
    "flask": "Flask", "javascript": "JavaScript", "html-css": "HTML and CSS", "sqlite": "SQLite",
    "laravel": "Laravel", "bagisto": "Bagisto", "laravel-herd": "Laravel Herd", "widgetizer": "Widgetizer",
    "gcp": "Google Cloud Platform", "linux": "Ubuntu Linux", "nginx": "Nginx", "docker": "Docker",
    "ssl": "SSL and auto renewal", "duckdns": "DuckDNS", "git": "Git", "github": "GitHub",
    "arcgis": "ArcGIS", "qgis": "QGIS", "earth-engine": "Google Earth Engine", "sentinel-hub": "Sentinel Hub",
}

# ---------------------------------------------------------------------------
# 5. Projects
#    publish: set to False to hide a project from the website.
#    status: "Live", "Delivered", "Ongoing" or "In progress"
#    cover: agri, chart, flow, erp, web, map, survey, ledger, cloud
# ---------------------------------------------------------------------------
EXPORTER = "A Swiss owned fruit processor and exporter in West Africa"

PROJECTS = [
    {
        "slug": "orchardone",
        "title": "OrchardOne outgrower management system",
        "summary": "Farmers, plots, field officers, crop calendar and farmer loans in one system, with an offline app for the field.",
        "client": "FieldBridge Analytics product", "countries": ["Ghana", "Côte d'Ivoire", "Burkina Faso"], "year": "2026",
        "services": ["custom-software", "data-analytics-bi"], "industries": ["agriculture-agribusiness"],
        "tools": ["python", "frappe", "mariadb", "javascript", "html-css", "docker", "linux"],
        "status": "Live", "cover": "erp", "featured": True, "publish": True,
        "link": "../../orchardone/",
        "challenge": (
            "Outgrower schemes for mango, cashew, cocoa and similar crops run on paper forms, "
            "WhatsApp photos and spreadsheets. Managers cannot see which tasks are late, field "
            "officers lose data when there is no network, and farmer loans are hard to track."
        ),
        "built": [
            "Farmer and plot registration with GPS boundaries mapped by walking the plot",
            "A crop calendar that creates every task, from pruning and paclobutrazol to flowering and harvest",
            "An offline field officer app that saves photos and GPS and sends itself when the network returns",
            "Farmer loans with approvals, repayments and recovery tracking",
            "A management web portal with live season overview, officer performance and plot maps",
            "Excel export on every report, and hosting online or on the client's own server",
        ],
        "results": [
            "One system from field to harvest for managers and field officers",
            "Photos and GPS proof on every field record",
            "The client owns the system and the data",
        ],
    },
    # --- Agriculture and supply chain -------------------------------------
    {
        "slug": "farmer-sms-notification-system",
        "title": "Farmer SMS notification system",
        "summary": "Automatic SMS alerts that tell over 2,000 smallholder farmers how their fruit was graded.",
        "client": EXPORTER, "countries": ["Ghana"], "year": "",
        "services": ["data-engineering-automation"], "industries": ["agriculture-agribusiness"],
        "tools": ["kobocollect", "google-sheets-api", "make", "textbee"],
        "status": "Live", "cover": "sms", "featured": True, "publish": True,
        "challenge": (
            "Farmers need to know how each delivery was graded so they can improve the next "
            "one. Passing results on one farmer at a time by phone does not work for a "
            "supply base of thousands."
        ),
        "built": [
            "Grading results captured on KoboCollect at the reception point",
            "Submissions synced into Google Sheets as a live log",
            "A Make.com scenario that reads each new record and picks the right message for the grade",
            "SMS delivery through the TextBee gateway in plain language",
            "A test phase with a small farmer group before rollout to the full base",
        ],
        "results": [
            "Grade based alerts sent to more than 2,000 smallholder farmers",
            "Each farmer gets a written record of the grade for every delivery",
            "No manual calling or messaging by staff",
        ],
    },
    {
        "slug": "multi-source-etl-pipeline",
        "title": "Three country data pipeline",
        "summary": "Automated pipelines joining SAP ERP, KoboCollect, Cropin, GIS and weather data into one reporting layer.",
        "client": EXPORTER, "countries": ["Ghana", "Côte d'Ivoire", "Burkina Faso"], "year": "",
        "services": ["data-engineering-automation", "data-analytics-bi"], "industries": ["agriculture-agribusiness"],
        "tools": ["python", "pandas", "sql", "sap-erp", "kobocollect", "cropin-api", "rest-api", "power-bi"],
        "status": "Live", "cover": "flow", "featured": True, "publish": True,
        "challenge": (
            "Farmer, field and production data sat in SAP, two mobile data collection tools, "
            "GIS platforms and weather services. Every report meant exporting and stitching "
            "files together by hand for three countries."
        ),
        "built": [
            "Extraction from SAP ERP, KoboCollect, Cropin, GIS platforms and weather APIs",
            "A shared schema for farmers, fields and production across the three countries",
            "Validation, deduplication and gap resolution on every load",
            "A unified reporting layer feeding Power BI",
        ],
        "results": [
            "Over 3,000 farmer, field and production records managed in one system",
            "Manual consolidation across three countries removed",
            "One version of the numbers for West Africa and the Swiss head office",
        ],
    },
    {
        "slug": "pineapple-production-dashboard",
        "title": "Pineapple production management dashboard",
        "summary": "A management dashboard following pineapple from planting and forcing through to factory intake.",
        "client": EXPORTER, "countries": ["Ghana"], "year": "2026",
        "services": ["data-analytics-bi"], "industries": ["agriculture-agribusiness"],
        "tools": ["excel", "power-bi"],
        "status": "Live", "cover": "chart", "featured": True, "publish": True,
        "challenge": (
            "Management needed one place to see the whole production cycle: what was planted, "
            "what was forced, when it would mature, its quality and what actually reached the "
            "factory."
        ),
        "built": [
            "A dashboard sheet with headline KPIs and charts",
            "Linked data tabs for planting, forcing, crop stages, maturity, quality, farmer support and raw material intake",
            "A quality section reviewing Brix results with specific analysis and recommended actions",
            "Consistent formatting so the report reads the same every month",
        ],
        "results": [
            "One report covering the full crop cycle for management meetings",
            "Quality issues raised with clear actions attached",
        ],
    },
    {
        "slug": "pineapple-quality-analysis",
        "title": "Raw material pineapple quality analysis",
        "summary": "Season on season quality analysis by variety to find where raw material quality was slipping.",
        "client": EXPORTER, "countries": ["Ghana"], "year": "2026",
        "services": ["data-analytics-bi"], "industries": ["agriculture-agribusiness"],
        "tools": ["excel"],
        "status": "Delivered", "cover": "chart", "featured": False, "publish": True,
        "challenge": (
            "The factory was seeing quality problems in incoming pineapple. Management asked "
            "for an analysis comparing the 2025 and 2026 major seasons to find out what had "
            "changed and where."
        ),
        "built": [
            "Comparison of maturity indicators and defects between seasons",
            "Time from forcing to harvest and from delivery to processing",
            "Separate analysis for MD2, Smooth Cayenne, Sugar Loaf Organic and the organic lines",
            "Breakdown by growing area to locate problem zones",
        ],
        "results": [
            "Quality issues traced to specific varieties, stages and areas",
            "A one sheet per variety report management can act on",
        ],
    },
    {
        "slug": "mango-forecast-vs-actual",
        "title": "Mango supply forecast against actual",
        "summary": "Three seasons of forecast and delivered mango volumes compared farmer by farmer.",
        "client": EXPORTER, "countries": ["Ghana"], "year": "2026",
        "services": ["data-analytics-bi"], "industries": ["agriculture-agribusiness"],
        "tools": ["excel"],
        "status": "Delivered", "cover": "chart", "featured": False, "publish": True,
        "challenge": (
            "Sourcing plans depended on farmer supply forecasts, but nobody had checked how "
            "accurate those forecasts had been over time."
        ),
        "built": [
            "A multi tab Excel workbook covering the 2024, 2025 and 2026 seasons",
            "An executive dashboard with KPI cards and formula driven charts",
            "Farmer level detail showing who over and under delivered",
        ],
        "results": [
            "A clear picture of forecast accuracy across three seasons",
            "Evidence to adjust how future sourcing forecasts are made",
        ],
    },
    {
        "slug": "mango-field-pricing-report",
        "title": "Mango field pricing report",
        "summary": "Field data on farm practices compared with database records to support a mango pricing model.",
        "client": EXPORTER, "countries": ["Ghana"], "year": "2026",
        "services": ["research-surveys-mel", "data-analytics-bi"], "industries": ["agriculture-agribusiness"],
        "tools": ["excel"],
        "status": "Ongoing", "cover": "survey", "featured": False, "publish": True,
        "challenge": (
            "A new pricing model for mango needed reliable information on what farmers were "
            "actually doing on their farms, from pruning to fungicide and paclobutrazol use."
        ),
        "built": [
            "Field data collection on farm activities",
            "Comparison of field reports with activity records in the database",
            "Dedicated sections for pruning, fungicide and paclobutrazol application",
        ],
        "results": [
            "Pricing discussions based on checked field evidence",
            "Gaps between reported and recorded activities made visible",
        ],
    },
    {
        "slug": "weekly-visit-summary-automation",
        "title": "Weekly field visit reporting",
        "summary": "Field officer visits pulled from the Cropin API and emailed as a report every Monday.",
        "client": EXPORTER, "countries": ["Ghana", "Côte d'Ivoire"], "year": "2026",
        "services": ["data-engineering-automation"], "industries": ["agriculture-agribusiness"],
        "tools": ["cropin-api", "google-apps-script", "excel"],
        "status": "Ongoing", "cover": "flow", "featured": False, "publish": True,
        "challenge": (
            "Each week someone exported field officers' farmer visit data and built a summary "
            "by hand for each crop and country. Repeat submissions inflated the counts."
        ),
        "built": [
            "An Excel report filtered by week, country and crop",
            "Duplicate rule: same date, farmer, plot and form counted once",
            "Every field officer listed, including those with no visits that week",
            "A Google Apps Script version that pulls data from the Cropin API and emails the report each Monday",
        ],
        "results": [
            "Visit reports arrive automatically at the start of each week",
            "Accurate counts with duplicates removed",
        ],
    },
    {
        "slug": "triennial-supplier-assessment",
        "title": "Triennial supplier assessment",
        "summary": "A supplier assessment in Ghana and Côte d'Ivoire, from mobile data collection to the report for donors.",
        "client": EXPORTER, "countries": ["Ghana", "Côte d'Ivoire"], "year": "2022 to 2026",
        "services": ["research-surveys-mel", "data-analytics-bi"], "industries": ["agriculture-agribusiness", "ngos-development"],
        "tools": ["kobocollect", "excel"],
        "status": "Ongoing", "cover": "survey", "featured": False, "publish": True,
        "challenge": (
            "Every three years the company assesses its supplier base for stakeholders and "
            "donor funders. The report has to be consistent with the previous cycle and stand "
            "up to questions."
        ),
        "built": [
            "Mobile assessment forms for field officers",
            "Data cleaning and analysis building on the previous cycle",
            "Farmers with several certificates counted once and flagged, not double counted",
            "A structured report for stakeholders and donors",
        ],
        "results": [
            "A reference report the team can return to when questions come up",
            "Totals that reconcile across every table",
        ],
    },
    {
        "slug": "farmer-surveys-enumerator-training",
        "title": "Farmer surveys in three countries",
        "summary": "Surveys of more than 350 farmers with over 20 enumerators trained and supervised.",
        "client": EXPORTER, "countries": ["Ghana", "Côte d'Ivoire", "Burkina Faso"], "year": "2022 to now",
        "services": ["research-surveys-mel", "training-capacity-building"], "industries": ["agriculture-agribusiness", "ngos-development"],
        "tools": ["kobocollect", "cropin"],
        "status": "Ongoing", "cover": "survey", "featured": False, "publish": True,
        "challenge": (
            "Field data is only as good as the people collecting it. Enumerators and extension "
            "officers worked in several languages across three countries with different levels "
            "of experience."
        ),
        "built": [
            "Survey instruments in KoboCollect and Cropin mapped to the central database",
            "Training on the apps, informed consent and data quality standards",
            "Daily supervision and feedback during fieldwork",
        ],
        "results": [
            "More than 350 farmers surveyed",
            "More than 20 enumerators and extension officers trained",
        ],
    },
    {
        "slug": "climate-yield-forecasting",
        "title": "Climate and yield forecasting",
        "summary": "Regression and forecasting models to predict sourcing needs and measure climate effects on yield.",
        "client": EXPORTER, "countries": ["Ghana"], "year": "",
        "services": ["data-analytics-bi"], "industries": ["agriculture-agribusiness"],
        "tools": ["python", "r", "rest-api"],
        "status": "Ongoing", "cover": "chart", "featured": False, "publish": True,
        "challenge": "Sourcing teams needed to plan volumes ahead of each season while rainfall and temperature kept shifting.",
        "built": [
            "Weather data pulled from APIs and joined to production records",
            "Regression models measuring the effect of climate variables on yield",
            "Time series forecasts of sourcing needs",
        ],
        "results": ["Sourcing plans backed by statistical forecasts", "Clearer understanding of climate risk to supply"],
    },
    {
        "slug": "leadership-power-bi-dashboards",
        "title": "Power BI dashboards for leadership",
        "summary": "Dashboards for West Africa leadership and the Swiss head office, with training for the teams using them.",
        "client": EXPORTER, "countries": ["Ghana", "Côte d'Ivoire", "Burkina Faso"], "year": "2022 to now",
        "services": ["data-analytics-bi", "training-capacity-building"], "industries": ["agriculture-agribusiness"],
        "tools": ["power-bi", "sql", "excel"],
        "status": "Live", "cover": "chart", "featured": False, "publish": True,
        "challenge": "Leadership in West Africa and Switzerland received static reports that were out of date by the time they were read.",
        "built": [
            "Power BI dashboards on top of the unified data layer",
            "Training for finance, agronomy and sustainability teams",
            "User support on data and reporting questions",
        ],
        "results": ["Manual reporting time cut by more than 30 percent", "Teams able to read and question their own data"],
    },
    # --- Operations reporting --------------------------------------------
    {
        "slug": "labour-turnout-report",
        "title": "Labour turnout report automation",
        "summary": "A daily labour sheet that was copied every day, replaced by one data sheet, one report and one print layout.",
        "client": EXPORTER, "countries": ["Ghana"], "year": "2026",
        "services": ["data-engineering-automation"], "industries": ["agriculture-agribusiness"],
        "tools": ["excel"],
        "status": "Delivered", "cover": "ledger", "featured": False, "publish": True,
        "challenge": "The labour monitoring sheet was duplicated as a new tab every day, so the workbook grew endlessly and totals were hard to trust.",
        "built": ["A single data entry sheet", "A report sheet that summarises any day or period", "A print ready sample sheet"],
        "results": ["One clean workbook instead of a new tab every day", "Labour figures available for any date in seconds"],
    },
    {
        "slug": "production-attendance-report",
        "title": "Production attendance report",
        "summary": "A weekly attendance report that updates when you pick a Monday to Sunday week.",
        "client": EXPORTER, "countries": ["Ghana"], "year": "2026",
        "services": ["data-engineering-automation"], "industries": ["agriculture-agribusiness"],
        "tools": ["excel"],
        "status": "Delivered", "cover": "ledger", "featured": False, "publish": True,
        "challenge": "Attendance was reported by hand each week, with formatting and totals rebuilt every time.",
        "built": ["A data sheet for daily attendance", "A linked report sheet with a week selector running Monday to Sunday"],
        "results": ["Weekly attendance ready by choosing a week", "Consistent figures from week to week"],
    },
    {
        "slug": "data-exchange-programme",
        "title": "Production reporting move from Word to Excel",
        "summary": "Daily and weekly production reports moved from Word screenshots to structured Excel templates.",
        "client": EXPORTER, "countries": ["Ghana"], "year": "2026",
        "services": ["data-engineering-automation", "training-capacity-building"], "industries": ["agriculture-agribusiness"],
        "tools": ["excel"],
        "status": "Ongoing", "cover": "ledger", "featured": False, "publish": True,
        "challenge": "The production team typed reports in Word and shared screenshots with management, so none of the numbers could be analysed.",
        "built": [
            "Excel templates for daily and weekly production reports",
            "A monthly staff schedule running from the 21st to the 20th",
            "Support for the team as they switched over",
        ],
        "results": ["Production data that can be totalled, compared and charted", "A first step towards automated production dashboards"],
    },
    # --- ERP, software and web -------------------------------------------
    {
        "slug": "erpnext-production-deployment",
        "title": "ERPNext production deployment on Google Cloud",
        "summary": "A production ERPNext v15 instance with Nginx, Docker, SSL and automatic certificate renewal.",
        "client": "FieldBridge Analytics", "countries": ["Ghana"], "year": "2026",
        "services": ["erp-systems", "cloud-devops"], "industries": ["smes-community", "agriculture-agribusiness"],
        "tools": ["erpnext", "frappe", "gcp", "linux", "nginx", "docker", "ssl", "duckdns", "mariadb"],
        "status": "Live", "cover": "cloud", "featured": True, "publish": True,
        "link": "https://fieldbridge-analytics.duckdns.org",
        "challenge": "We needed a secure, always on ERPNext environment to run client modules and demonstrate them, without paying for managed hosting.",
        "built": [
            "Ubuntu virtual machine on Google Cloud Platform",
            "ERPNext v15 and Frappe installed for production",
            "Nginx reverse proxy, Docker and a custom domain",
            "SSL certificates with automated renewal",
        ],
        "results": ["A live production ERP used for client builds and demos", "A repeatable setup we now use for client deployments"],
    },
    {
        "slug": "frappe-agribusiness-modules",
        "title": "ERPNext modules for agribusiness",
        "summary": "Custom Frappe DocTypes for farmer registration, crop cycles and input usage with automated reports.",
        "client": "FieldBridge Analytics", "countries": ["Ghana"], "year": "2026",
        "services": ["erp-systems"], "industries": ["agriculture-agribusiness"],
        "tools": ["frappe", "erpnext", "python", "mariadb"],
        "status": "Live", "cover": "erp", "featured": False, "publish": True,
        "challenge": "Standard ERP software has no place for farmers, plots and crop cycles, which are the core of an outgrower business.",
        "built": [
            "Farmer registration DocType with linked plots",
            "Crop cycle management from planting to harvest",
            "Input usage logging per farmer and plot",
            "Automated reports built on the new records",
        ],
        "results": ["Farm operations and company accounts in one system", "Client requirements turned into structured data models"],
    },
    {
        "slug": "plot-registration-web-app",
        "title": "Plot registration web app",
        "summary": "A mobile friendly app that field teams use to register plots and capture agronomic data remotely.",
        "client": "An agribusiness client in Ghana", "countries": ["Ghana"], "year": "2026",
        "services": ["custom-software", "gis-geospatial"], "industries": ["agriculture-agribusiness"],
        "tools": ["google-apps-script", "google-sheets-api", "javascript", "html-css"],
        "status": "Live", "cover": "map", "featured": False, "publish": True,
        "challenge": "Field teams were registering plots on paper and the office retyped everything, often weeks later.",
        "built": [
            "A Google Apps Script web app that runs in any phone browser",
            "Google Sheets as a simple backend the client can open",
            "Plot registration and agronomic data capture forms",
        ],
        "results": ["Plots registered from the field the same day", "No new software licences for the client"],
    },
    {
        "slug": "crop-yield-prediction-app",
        "title": "Crop yield prediction app",
        "summary": "A full stack Flask application that predicts crop yield with machine learning models.",
        "client": "Open source project", "countries": ["Ghana"], "year": "",
        "services": ["custom-software", "data-analytics-bi"], "industries": ["agriculture-agribusiness", "research-institutions"],
        "tools": ["python", "flask", "javascript", "html-css", "sqlite"],
        "status": "Live", "cover": "chart", "featured": False, "publish": True,
        "link": "https://github.com/kumahgeorge208/agri_app",
        "challenge": "We wanted to show how a trained yield model can be put in the hands of non technical users through a simple web interface.",
        "built": ["Machine learning models trained in Python", "A Flask backend with SQLite storage", "A clean HTML, CSS and JavaScript front end"],
        "results": ["A working end to end ML application", "Source code available on GitHub"],
    },
    {
        "slug": "mango-clinic-website",
        "title": "Mango Clinic website",
        "summary": "A business website with a careers page for an agribusiness client, rebuilt after a rebrand.",
        "client": "Mango Clinic", "countries": ["Ghana"], "year": "2026",
        "services": ["website-development"], "industries": ["smes-community", "agriculture-agribusiness"],
        "tools": ["widgetizer", "html-css", "javascript"],
        "status": "Live", "cover": "web", "featured": False, "publish": True,
        "link": "https://mangoclinic.org/",
        "challenge": "The client rebranded from Sweet Splendor Farms to Mango Clinic and needed a new site that matched the new name and could advertise job openings.",
        "built": ["A rebuilt website on the Widgetizer Greenfield template", "A careers page for job vacancies", "Domain and go live support"],
        "results": ["New brand live at mangoclinic.org", "A place to recruit staff online"],
    },
    {
        "slug": "bagisto-ecommerce-platform",
        "title": "E-commerce store platform",
        "summary": "A Bagisto (Laravel) base for client online stores, with a visual theme editor clients can use.",
        "client": "FieldBridge Analytics", "countries": ["Ghana"], "year": "2026",
        "services": ["website-development"], "industries": ["smes-community"],
        "tools": ["bagisto", "laravel", "laravel-herd", "mariadb"],
        "status": "In progress", "cover": "web", "featured": False, "publish": True,
        "challenge": "Small businesses want to sell online but WordPress stores are slow, plugin heavy and easy to break.",
        "built": ["A Bagisto store on Laravel as our standard e-commerce base", "The Visual Debut theme editor so owners can change their store without code", "Local development on Laravel Herd"],
        "results": ["A ready base for client stores", "Store owners can edit pages visually"],
    },
    {
        "slug": "nick-j-enterprise-receipt",
        "title": "Nick-J Enterprise receipt",
        "summary": "A branded sales receipt for a trading business.",
        "client": "Nick-J Enterprise", "countries": ["Ghana"], "year": "2026",
        "services": ["custom-software"], "industries": ["smes-community"],
        "tools": ["excel"],
        "status": "In progress", "cover": "ledger", "featured": False, "publish": True,
        "challenge": "The business needed a professional receipt that reflects its brand and records each sale clearly.",
        "built": ["A branded receipt layout", "Fields for items, quantities, totals and customer details"],
        "results": ["Professional receipts for customers", "Cleaner sales records for the owner"],
    },
    # --- Nonprofits and community ----------------------------------------
    {
        "slug": "church-finance-attendance-reports",
        "title": "Finance and attendance reporting for a church",
        "summary": "Automated financial and attendance reports in Ghana cedis with weekly, monthly and yearly comparisons.",
        "client": "Liberation Ministry International", "countries": ["Ghana"], "year": "2026",
        "services": ["data-engineering-automation", "data-analytics-bi"], "industries": ["smes-community"],
        "tools": ["excel"],
        "status": "In progress", "cover": "ledger", "featured": False, "publish": True,
        "challenge": "Offerings, expenses and attendance were recorded by hand, and leaders had no easy way to compare one week or month with another.",
        "built": [
            "A financial report in Ghana cedis with simple data entry",
            "A separate attendance report",
            "Weekly, monthly and yearly comparisons with charts",
            "Branded layout with the church logo",
        ],
        "results": ["Leaders see giving and attendance trends at a glance", "Records ready for audits and annual meetings"],
    },
    # --- Research and public data ----------------------------------------
    {
        "slug": "youth-employment-research",
        "title": "Youth employment research",
        "summary": "Primary research on employer recruitment and youth employment outcomes for national policy.",
        "client": "International Growth Centre and Youth Employment Agency", "countries": ["Ghana"], "year": "2021 to 2022",
        "services": ["research-surveys-mel"], "industries": ["research-institutions", "ngos-development"],
        "tools": ["excel"],
        "status": "Delivered", "cover": "survey", "featured": False, "publish": True,
        "challenge": "Policy makers needed evidence on how employers recruit young people and what happens to youth after employment programmes.",
        "built": [
            "Collection and quality checks of primary research data",
            "Support with survey design, fieldwork planning and validation",
            "Coordination with communities, employers and government agencies",
        ],
        "results": ["Clean, confidential data delivered for national policy research", "Strict ethical standards kept throughout"],
    },
    {
        "slug": "agriintel-africa",
        "title": "AgriIntel Africa",
        "summary": "A food security monitoring platform combining World Bank and FAOSTAT data with local field data.",
        "client": "FieldBridge Analytics", "countries": ["Ghana", "West Africa"], "year": "",
        "services": ["data-engineering-automation", "data-analytics-bi"], "industries": ["ngos-development", "research-institutions"],
        "tools": ["rest-api", "javascript", "html-css", "python"],
        "status": "Live", "cover": "map", "featured": True, "publish": True,
        "link": "https://kumahgeorge208.github.io/AgriIntel-Africa",
        "challenge": "Food security data is published by many agencies in different formats, which makes quick comparison hard for analysts and programme staff.",
        "built": ["Live connections to World Bank and FAOSTAT APIs", "Integration with local field data", "Interactive charts and indicators in the browser"],
        "results": ["A free public platform anyone can use", "A working example of API driven monitoring"],
    },
    {
        "slug": "ghana-forestry-watch",
        "title": "Ghana Forestry Watch",
        "summary": "A governance dashboard tracking forest cover, concessions and compliance in Ghana.",
        "client": "FieldBridge Analytics", "countries": ["Ghana"], "year": "",
        "services": ["gis-geospatial", "data-analytics-bi"], "industries": ["ngos-development", "research-institutions"],
        "tools": ["earth-engine", "qgis", "javascript", "html-css"],
        "status": "Live", "cover": "map", "featured": False, "publish": True,
        "link": "https://kumahgeorge208.github.io/GHANA-FORESTRY-WATCH",
        "challenge": "Information on forest loss, concessions and compliance is scattered, which weakens public oversight.",
        "built": ["Forest cover indicators from remote sensing", "Concession and compliance tracking", "A public dashboard"],
        "results": ["Open access to forest governance data", "A tool for journalists, NGOs and researchers"],
    },
    {
        "slug": "fao-ghana-maize-dashboard",
        "title": "Ghana maize production dashboard",
        "summary": "A public Looker Studio dashboard of FAO maize production data for Ghana from 1990 to 2023.",
        "client": "FieldBridge Analytics", "countries": ["Ghana"], "year": "",
        "services": ["data-analytics-bi"], "industries": ["research-institutions", "agriculture-agribusiness"],
        "tools": ["looker-studio", "excel"],
        "status": "Live", "cover": "chart", "featured": False, "publish": True,
        "challenge": "Long term maize trends are useful for planning but the raw FAO tables are hard to read.",
        "built": ["Cleaned FAO data for 1990 to 2023", "A Looker Studio dashboard for area, yield and production"],
        "results": ["Three decades of maize trends in one view", "Free for students, researchers and planners"],
    },
]

# ---------------------------------------------------------------------------
# 6. Solutions (packaged offers)
# ---------------------------------------------------------------------------
SOLUTIONS = [
    {
        "slug": "orchardone",
        "name": "OrchardOne",
        "short": "Outgrower management from field to harvest: farmers, plots, field officers, crop calendar and farmer loans.",
        "includes": ["Management web portal", "Offline app for field officers", "GPS plot mapping and photo proof", "Farmer loans, approvals and recovery", "Dashboards and Excel reports"],
        "for": "Mango, cashew, cocoa, pineapple and other outgrower schemes",
        "projects": ["orchardone"],
        "page": "orchardone/",
    },
    {
        "slug": "custom-systems",
        "name": "Custom Systems, Hosted Your Way",
        "short": "A system built for your organisation, running on our cloud, online on your domain, or on your own local server.",
        "includes": ["Requirements workshop with your team", "Web portal and optional offline mobile app", "Your choice of hosting: cloud, online or local", "Training, handover and support"],
        "for": "Organisations whose work no longer fits spreadsheets",
        "projects": ["orchardone", "frappe-agribusiness-modules", "plot-registration-web-app"],
    },
    {
        "slug": "farmer-connect",
        "name": "FieldBridge Farmer Connect",
        "short": "SMS alerts for farmer networks: grades, payments, meeting reminders and advisories.",
        "includes": ["Data capture form in KoboCollect or your existing tool", "Automated message rules", "SMS gateway setup", "Delivery log and monthly summary"],
        "for": "Outgrower schemes, cooperatives and farmer programmes",
        "projects": ["farmer-sms-notification-system"],
    },
    {
        "slug": "erp-for-agribusiness",
        "name": "FieldBridge ERP for Agribusiness",
        "short": "ERPNext with farmer, plot, crop cycle and input modules, hosted on your own server.",
        "includes": ["ERPNext v15 deployment with SSL", "Farmer and crop cycle modules", "Data migration from Excel", "Staff training and 30 days of support"],
        "for": "Aggregators, processors and commercial farms",
        "projects": ["erpnext-production-deployment", "frappe-agribusiness-modules"],
    },
    {
        "slug": "field-reporting-kit",
        "name": "Field Reporting Automation Kit",
        "short": "Weekly visit, labour and attendance reports that build themselves.",
        "includes": ["Report templates matched to your forms", "Duplicate and validation rules", "Scheduled email delivery", "A short guide for your team"],
        "for": "Operations and field teams in agriculture and manufacturing",
        "projects": ["weekly-visit-summary-automation", "labour-turnout-report", "production-attendance-report"],
    },
    {
        "slug": "organisation-reporting",
        "name": "Organisation Finance and Operations Reporting",
        "short": "Simple data entry with automatic weekly, monthly and yearly reports on income, expenses, attendance, members, sales or stock.",
        "includes": ["Income and expense reports in your currency", "Attendance, membership or sales reports", "Weekly, monthly and yearly comparison charts", "Your logo and layout, in Excel or as a web system"],
        "for": "Any organisation that values its data: NGOs, churches, schools, associations, cooperatives and SMEs",
        "projects": ["church-finance-attendance-reports"],
    },
    {
        "slug": "sme-web-package",
        "name": "Business Website and Online Store",
        "short": "A fast business website, with an online store when you are ready to sell.",
        "includes": ["Mobile first website", "Bagisto online store option", "Domain, hosting and SSL", "Training to update your own content"],
        "for": "Small businesses, clinics and farms",
        "projects": ["mango-clinic-website", "bagisto-ecommerce-platform"],
    },
    {
        "slug": "mel-data-system",
        "name": "MEL Data System",
        "short": "From indicator framework to digital forms, quality checks and a donor ready dashboard.",
        "includes": ["Indicator framework review", "Digital forms and enumerator training", "Quality assurance routine", "Power BI or Looker dashboard"],
        "for": "Donor funded programmes and NGOs",
        "projects": ["triennial-supplier-assessment", "farmer-surveys-enumerator-training"],
    },
]

# ---------------------------------------------------------------------------
# OrchardOne product page
# ---------------------------------------------------------------------------
ORCHARDONE = {
    "tagline": "Outgrower management, from field to harvest",
    "intro": (
        "One system for your farmers, plots, field officers, crop calendar and farmer loans. "
        "A web portal for managers and an offline app for the field."
    ),
    "features": [
        ("Farmers and plots with GPS boundaries", "Register farmers and map each plot by walking its boundary with a phone."),
        ("A crop calendar that creates every task", "Set the season once. Pruning, paclobutrazol, flowering checks and harvest tasks are created and assigned automatically."),
        ("Offline app for field officers", "Forms save on the phone with no network and send themselves when the network returns."),
        ("Photos and GPS proof on every record", "Each visit carries photos, time and location, so you can trust what the field reports."),
        ("Farmer loans, approvals and recovery", "Input and cash loans with manager approval, repayment schedules and recovery tracking."),
        ("Dashboards and Excel reports", "Season overview, crop calendar progress, plot maps and officer performance. Every report exports to Excel."),
        ("Works for many crops", "Mango, cashew, cocoa, pineapple, citrus and more."),
        ("You own your system and your data", "Hosted by us, online on your domain, or installed on your own server."),
    ],
    "brochure": ["orchardone-1.png", "orchardone-2.png", "orchardone-3.png", "orchardone-4.png"],
}

HOSTING = [
    ("Hosted by us", "We run the system on a secure cloud server with backups, SSL and updates. You just log in."),
    ("Online on your domain", "Published on your own web address and cloud account, so the system carries your name."),
    ("On your own server", "Installed on a computer or server in your office. It works on your local network, even when the internet is down."),
]

DEMOS = [
    {"name": "AgriIntel Africa", "text": "Food security indicators from the World Bank and FAOSTAT, combined with local field data.", "url": "https://kumahgeorge208.github.io/AgriIntel-Africa", "project": "agriintel-africa", "cover": "map"},
    {"name": "Ghana Forestry Watch", "text": "Forest cover, concessions and compliance in Ghana.", "url": "https://kumahgeorge208.github.io/GHANA-FORESTRY-WATCH", "project": "ghana-forestry-watch", "cover": "map"},
    {"name": "Crop yield prediction app", "text": "Source code for a Flask and machine learning yield predictor.", "url": "https://github.com/kumahgeorge208/agri_app", "project": "crop-yield-prediction-app", "cover": "chart"},
    {"name": "ERPNext demo server", "text": "Our production ERPNext v15 instance. Ask us for a demo login.", "url": "https://fieldbridge-analytics.duckdns.org", "project": "erpnext-production-deployment", "cover": "cloud"},
]

# ---------------------------------------------------------------------------
# 7. About
# ---------------------------------------------------------------------------
ABOUT = {
    "intro": (
        "FieldBridge Analytics was founded by George Kumah, a data strategy and analytics "
        "specialist with more than six years of experience in field research, data "
        "management and reporting in Ghana and West Africa."
    ),
    "story": [
        "George started out analysing daily production and yield data at a fruit processing company in the Eastern Region. He then joined national policy research on youth employment with the International Growth Centre and the Youth Employment Agency, collecting and checking primary data in communities across Ghana.",
        "Since 2022 he has run the monitoring data system for a fruit exporter's supply base in Ghana, Côte d'Ivoire and Burkina Faso. That work covers survey design, training enumerators, building pipelines from SAP and mobile tools, and dashboards read in West Africa and at the Swiss head office.",
        "FieldBridge grew out of that experience. The name says what we do: we build the bridge between what happens in the field and the decisions made in the office.",
    ],
    "timeline": [
        ("2016 to 2019", "Higher National Diploma, Mathematics and Statistics, Accra Technical University"),
        ("2019 to 2020", "Production data analyst, fruit processing, Eastern Region"),
        ("2021 to 2022", "Research data analyst, International Growth Centre and Youth Employment Agency"),
        ("2021 to 2023", "Bachelor of Commerce (Finance), University of Cape Coast"),
        ("2022 to now", "Data strategy and analytics specialist, West African fruit supply chain"),
        ("2024 to 2025", "MSc Social Science Data Management and Analysis, University of Cape Coast"),
        ("2026", "FieldBridge Analytics founded"),
        ("2026 to now", "MSc Financial Engineering, World Quant University"),
    ],
    "certifications": [
        "Frappe and ERPNext Developer: Production Deployment on Google Cloud (2026)",
        "Anthropic: AI Foundations and Prompt Engineering (2026)",
        "PM4NGOs: MEAL and Financial Management for Development Professionals (2026)",
        "Atingi: Project Planning and AI in Emerging Technologies (2025)",
        "Global Research and Analysis for Public Health: Data Analysis, Visualisation and Machine Learning in R (2024)",
        "CERSGIS: Geospatial Data Collection and Analysis with QGIS (2022)",
    ],
    "languages": ["English", "Twi", "Fante", "Ga", "Ahanta", "Ewe"],
    "countries": ["Ghana", "Côte d'Ivoire", "Burkina Faso"],
    "values": [
        ("Field first", "We design for the enumerator with a phone in the rain, not only for the analyst at a desk."),
        ("Numbers that add up", "Every total reconciles. If a farmer holds two certificates, we say so instead of counting them twice."),
        ("Your data, your systems", "We build on tools you can own and run: open source ERP, your cloud account, your Google Drive."),
        ("Leave the team stronger", "Every project ends with training and simple documentation."),
    ],
}

STATS = [
    ("6+", "years in field research and data"),
    ("3", "countries: Ghana, Côte d'Ivoire, Burkina Faso"),
    ("3,000+", "farmer, field and production records managed"),
    ("2,000+", "farmers reached by automated SMS"),
    ("20+", "enumerators and officers trained"),
]

PROCESS = [
    ("Collect", "Digital forms, sampling and trained field teams. Consent and quality are built in from the first question."),
    ("Clean", "Validation, deduplication and standard schemas, so every record means the same thing in every country."),
    ("Connect", "Pipelines and ERP that join field data with finance, production and external sources."),
    ("Decide", "Dashboards, reports and alerts that put the answer in front of the person who has to act."),
]

# ---------------------------------------------------------------------------
# 8. Insights (articles). Body uses simple paragraphs separated by blank lines.
#    Lines starting with "## " become headings.
# ---------------------------------------------------------------------------
ARTICLES = [
    {
        "slug": "data-quality-checklist-field-surveys",
        "title": "A data quality checklist for field surveys",
        "date": "2026-11-20",
        "summary": "The checks we run before, during and after fieldwork so the numbers hold up later.",
        "body": """Most data problems are created in the field and discovered in the office, weeks later, when it is too late to go back to the farmer. A short routine during fieldwork prevents most of them.

## Before the team goes out

Test the form on the phones the enumerators will actually use. Set constraints on every numeric field so that a farm of 400 hectares or an age of 3 cannot be entered by mistake. Make IDs come from a list instead of free typing. Read the consent statement aloud in each language you will use and check that it still means the same thing.

## Every evening during fieldwork

Download the day's submissions and look for duplicates, missing GPS points, interviews that were too short and enumerators whose answers look too similar. Call the enumerator the same evening. A question asked the next morning is still fixable. A question asked a month later is not.

## Before analysis

Write down every cleaning rule you apply and keep the raw file untouched. If a farmer appears under two certificates or two buyers, flag it and count the farmer once. When a donor or auditor asks how you got a number, you should be able to show them the path from the raw record to the table.

## Who checks the checker

Back checks on a small random sample, done by someone other than the original enumerator, are the most reliable test of field data. Five percent is a good starting point.""",
    },
    {
        "slug": "from-word-screenshots-to-excel",
        "title": "Why we moved production reports from Word screenshots to Excel",
        "date": "2026-10-15",
        "summary": "A small change in how reports are typed can unlock months of data that was trapped in pictures.",
        "body": """For a long time the production team typed its daily report in Word, took a screenshot and shared it with management. The report looked fine. The problem was that nobody could add it up.

## Pictures are not data

A screenshot cannot be totalled for the month, compared with last season or charted. Every time management asked a question that went beyond one day, someone had to retype old reports by hand.

## What changed

We built simple Excel templates that follow the same layout the team already knew, so the switch felt familiar. Each day's figures now go into rows instead of a page. The weekly report pulls from those rows automatically.

## What it unlocked

Once the numbers were in rows, weekly and monthly totals, trends and comparisons came almost for free. The same idea applied to the labour turnout sheet, which had been copied into a new tab every day. One data sheet and one report sheet replaced a new tab for every day of the year.

## The lesson

Before buying a new system, check how the data is captured today. Often the biggest improvement is changing where people type, not what software they use.""",
    },
]
