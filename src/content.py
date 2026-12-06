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
        "short": "Questionnaires, fieldwork and data checks for programmes that have to report to funders.",
        "intro": (
            "A survey is only as good as its questions and the people asking them. We write the "
            "questionnaire with you, set it up on phones, train the enumerators and check the data "
            "every evening while the team is still in the field. Problems get fixed the next "
            "morning, not three months later when someone is writing the report."
        ),
        "deliverables": [
            "Questionnaires and digital forms in SurveyCTO, KoboCollect, ODK or Cropin",
            "Sampling plans and fieldwork schedules",
            "Enumerator training and day to day supervision",
            "Consent procedures that follow Ghana's Data Protection Act (Act 843)",
            "Evening data checks for duplicates, gaps and odd answers",
            "MEL frameworks and indicator tracking",
            "Baseline, endline and supplier assessment reports",
        ],
        "tools": ["surveycto", "kobocollect", "odk", "cropin", "limesurvey", "qualtrics", "open-foris-arena", "stata", "spss", "jamovi", "r"],
        "for": "NGOs, donor funded programmes, research teams and agribusiness sustainability units.",
        "icon": "survey",
    },
    {
        "slug": "data-analytics-bi",
        "name": "Data analytics and dashboards",
        "short": "Dashboards and reports your managers will actually open.",
        "intro": (
            "Most reports answer questions nobody asked. We start with the decisions your managers "
            "make each week and build the dashboard or Excel report around those. When the numbers "
            "need deeper work, we run the statistics in R, Stata, EViews or Python and explain the "
            "result in plain words."
        ),
        "deliverables": [
            "Power BI, Looker Studio and Tableau dashboards",
            "Excel management reports with formulas that update themselves",
            "Forecast against actual comparisons for supply, production and sales",
            "Regression, time series and forecasting in R, Python, Stata and EViews",
            "Quality analysis by product, area, season or supplier",
            "Clear write ups for management, boards and funders",
        ],
        "tools": ["power-bi", "looker-studio", "tableau", "excel", "r", "python", "stata", "spss", "eviews", "jamovi", "sql"],
        "for": "Managers, finance teams, head offices and programme leads.",
        "icon": "chart",
    },
    {
        "slug": "data-engineering-automation",
        "name": "Data engineering and automation",
        "short": "Stop copying and pasting. Let the reports build themselves.",
        "intro": (
            "If someone on your team spends every Monday morning joining five spreadsheets, that "
            "is a job for a machine. We connect your sources, whether that is an ERP, KoboCollect, "
            "Cropin or a weather service, clean the data on the way in, and set the reports, "
            "emails and SMS alerts to run on their own."
        ),
        "deliverables": [
            "Pipelines from ERP, survey tools, maps and online data sources",
            "Cleaning rules for duplicates, missing values and inconsistent names",
            "Weekly reports that arrive by email without anyone touching them",
            "SMS alerts to farmers, members or customers",
            "Google Apps Script and Google Sheets automations",
            "Excel workbooks that replace a new sheet every day with one data sheet and one report",
        ],
        "tools": ["python", "pandas", "numpy", "sql", "mariadb", "rest-api", "google-apps-script", "google-sheets-api", "make", "textbee", "cropin-api", "sap-erp"],
        "for": "Teams that spend more time preparing reports than reading them.",
        "icon": "flow",
    },
    {
        "slug": "erp-systems",
        "name": "ERP systems with ERPNext",
        "short": "ERPNext set up for farms, traders and service businesses.",
        "intro": (
            "ERPNext covers accounts, stock, buying, selling and HR, and because it is open source "
            "there are no licence fees. We install it on your server and add what a standard ERP "
            "doesn't have, like farmer registration and crop cycles, so the whole business runs "
            "in one place."
        ),
        "deliverables": [
            "ERPNext v15 on Google Cloud or your own server",
            "Custom forms, workflows and reports in Frappe",
            "Farmer, plot, crop cycle and input modules",
            "Moving your old Excel records into the system",
            "Staff training and user permissions",
            "Hosting, backups and support",
        ],
        "tools": ["erpnext", "frappe", "python", "mariadb", "gcp", "linux", "nginx", "docker"],
        "for": "Agribusinesses, aggregators, traders and SMEs ready to move off spreadsheets.",
        "icon": "erp",
    },
    {
        "slug": "custom-software",
        "name": "Custom software for organisations",
        "short": "Software built around the way your organisation works. Online, or on your own server.",
        "intro": (
            "Sometimes spreadsheets and ready made apps just don't fit. That's when we build the "
            "system you need: a web portal for managers, a phone app for staff in the field that "
            "works without network, approvals, and reports that export to Excel. You decide where "
            "it lives. We can host it, put it on your own web address, or install it on a computer "
            "in your office so it keeps running on your local network even when the internet is down."
        ),
        "deliverables": [
            "Web portals and internal systems for managers and staff",
            "Phone apps for field staff that save offline and sync later",
            "Modules for farmers, members, clients, stock or loans",
            "Approvals, user roles and a record of who changed what",
            "Dashboards and one click exports to Excel and PDF",
            "Hosting on our cloud, on your domain, or on your own local server",
            "Training, documentation and updates",
        ],
        "tools": ["python", "flask", "frappe", "javascript", "html-css", "mariadb", "sqlite", "google-apps-script", "docker", "linux"],
        "for": "Agribusinesses, NGOs, cooperatives, schools, clinics, churches and any organisation that takes its data seriously.",
        "icon": "app",
    },
    {
        "slug": "website-development",
        "name": "Website development",
        "short": "Websites and online stores for businesses that have outgrown WhatsApp.",
        "intro": (
            "WhatsApp, Instagram and TikTok are great for reaching people. They are not great for "
            "being found on Google or for looking established. We build fast, mobile friendly "
            "websites and online stores, set up your domain and business email, and show you how "
            "to update your own pages. No WordPress, and no monthly plugin headaches."
        ),
        "deliverables": [
            "Business, organisation and portfolio websites",
            "Online stores with a visual editor you can use yourself",
            "WhatsApp, call and enquiry buttons on every page",
            "Domain, hosting, SSL and business email",
            "Google Business Profile and basic search setup",
            "News, careers and gallery pages you can update",
        ],
        "tools": ["html-css", "javascript", "laravel", "bagisto", "laravel-herd", "widgetizer", "python", "github"],
        "for": "Small businesses, farms, clinics, churches, schools and NGOs.",
        "icon": "web",
    },
    {
        "slug": "cloud-devops",
        "name": "Cloud hosting and DevOps",
        "short": "Servers that stay up, stay secure and get backed up.",
        "intro": (
            "Every system needs somewhere to run. We set up the server, the domain, HTTPS and "
            "backups, and we write down how it all fits together, so you are never stuck with a "
            "setup only one person understands."
        ),
        "deliverables": [
            "Google Cloud and Ubuntu Linux servers",
            "Nginx and Docker setup",
            "HTTPS certificates that renew automatically",
            "Domains and DNS",
            "Git and GitHub for every change",
            "Backups, monitoring and security updates",
        ],
        "tools": ["gcp", "linux", "nginx", "docker", "ssl", "git", "github", "duckdns"],
        "for": "Anyone running ERPNext, a web app or a data tool in production.",
        "icon": "cloud",
    },
    {
        "slug": "gis-geospatial",
        "name": "GIS and mapping",
        "short": "Maps of plots, forests and project areas that people can act on.",
        "intro": (
            "Plenty of field problems turn out to be location problems. We map farm plots, follow "
            "forest cover with satellite images and link every location to your farmer and "
            "production records, so you can see where things are going well and where they are not."
        ),
        "deliverables": [
            "Plot registration and boundary mapping",
            "Satellite monitoring with Google Earth Engine and Sentinel Hub",
            "Forest cover and land use change",
            "Maps for reports and proposals",
            "Interactive web maps",
        ],
        "tools": ["arcgis", "qgis", "earth-engine", "sentinel-hub", "leaflet"],
        "for": "Agribusinesses, conservation programmes, researchers and public bodies.",
        "icon": "map",
    },
    {
        "slug": "training-capacity-building",
        "name": "Training and capacity building",
        "short": "Hands on training so your team can run things after we leave.",
        "intro": (
            "We train enumerators, extension officers, finance and agronomy teams using their own "
            "data, not textbook examples. Sessions are short and practical, and everyone leaves "
            "with a one page guide to keep at the desk."
        ),
        "deliverables": [
            "KoboCollect and Cropin training for field staff",
            "Power BI and Excel for people who are not analysts",
            "Data quality and consent training",
            "ERPNext user training",
            "Short guides and checklists",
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
        "short": "Outgrower schemes, processors, exporters and farmer groups.",
        "intro": (
            "We know outgrower work from the inside: forcing to harvest, Brix at intake, field "
            "officer visits, farmer loans, and how hard it is to keep thousands of farmer records "
            "clean across more than one country."
        ),
        "problems": [
            "Farmer, plot and production records spread across apps, ERP and Excel",
            "Quality problems at intake with no clear cause",
            "Supply forecasts nobody compares with what actually arrived",
            "Field visits that are hard to track",
            "Assessments and certification data that buyers and funders ask for",
        ],
        "services": ["custom-software", "research-surveys-mel", "data-engineering-automation", "data-analytics-bi", "erp-systems", "gis-geospatial"],
    },
    {
        "slug": "ngos-development",
        "name": "NGOs, health and development",
        "photo": "industry-ngo.jpg", "fb": "survey",
        "short": "Programmes that need credible data and reports funders trust.",
        "intro": (
            "Funders want evidence they can trace back to the raw data. We help programmes collect "
            "it properly, with consent and daily checks, and then present it in a way both "
            "programme staff and donors can follow. The same approach works for public health, as "
            "our malaria intelligence dashboard shows."
        ),
        "problems": [
            "MEL frameworks that exist on paper but not in the data",
            "Surveys full of missing or duplicated records",
            "Indicator reports that take weeks to put together",
            "Teams that need help reading their own data",
        ],
        "services": ["research-surveys-mel", "data-analytics-bi", "custom-software", "training-capacity-building", "gis-geospatial"],
    },
    {
        "slug": "research-institutions",
        "name": "Research and public data",
        "photo": "industry-research.jpg", "fb": "chart",
        "short": "Fieldwork, data management and analysis for researchers and policy work.",
        "intro": (
            "We have worked on national policy research on youth employment and built public "
            "dashboards on crops, gold exports, malaria and forests. Researchers come to us for "
            "fieldwork, data management plans and careful analysis in R, Stata, EViews and Python."
        ),
        "problems": [
            "Fieldwork across regions and languages",
            "Confidentiality and data management rules",
            "Large survey datasets that need cleaning and documenting",
            "Statistical and time series analysis",
        ],
        "services": ["research-surveys-mel", "data-analytics-bi", "gis-geospatial"],
    },
    {
        "slug": "smes-community",
        "name": "Businesses and organisations",
        "photo": "industry-sme.jpg", "fb": "web",
        "short": "Websites, custom systems, ERP and reporting for businesses, churches, schools and associations.",
        "intro": (
            "Smaller organisations deserve systems that work just as well as the big ones, at a "
            "price that makes sense. We build websites and online stores, custom systems hosted "
            "online or in your office, finance and attendance reporting, and ERPNext once Excel "
            "is no longer enough."
        ),
        "problems": [
            "No website, or one that is slow and hard to update",
            "Selling online without a proper store",
            "Finance and attendance records kept by hand",
            "Receipts and documents that don't look professional",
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
    ("Web and software", ["flask", "javascript", "html-css", "chartjs", "sqlite", "laravel", "bagisto", "laravel-herd", "widgetizer"]),
    ("Cloud and DevOps", ["gcp", "linux", "nginx", "docker", "ssl", "duckdns", "git", "github"]),
    ("GIS and remote sensing", ["arcgis", "qgis", "earth-engine", "sentinel-hub", "leaflet"]),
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
    "leaflet": "Leaflet maps", "chartjs": "Chart.js",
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
        "status": "Live", "cover": "sms", "featured": False, "publish": True,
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
        "status": "Live", "cover": "flow", "featured": False, "publish": True,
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
            "The same numbers for everyone, in every country",
        ],
    },
    {
        "slug": "pineapple-production-dashboard",
        "title": "Pineapple production management dashboard",
        "summary": "A management dashboard following pineapple from planting and forcing through to factory intake.",
        "client": EXPORTER, "countries": ["Ghana"], "year": "2026",
        "services": ["data-analytics-bi"], "industries": ["agriculture-agribusiness"],
        "tools": ["excel", "power-bi"],
        "status": "Live", "cover": "chart", "featured": False, "publish": True,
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
            "A report the team can go back to whenever questions come up",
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
        "summary": "Dashboards for leadership, plus training for the teams who use them.",
        "client": EXPORTER, "countries": ["Ghana", "Côte d'Ivoire", "Burkina Faso"], "year": "2022 to now",
        "services": ["data-analytics-bi", "training-capacity-building"], "industries": ["agriculture-agribusiness"],
        "tools": ["power-bi", "sql", "excel"],
        "status": "Live", "cover": "chart", "featured": False, "publish": True,
        "challenge": "Leadership received static reports that were already out of date by the time anyone read them.",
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
        "slug": "nick-j-enterprise-website",
        "title": "Nick-J Enterprise website",
        "summary": "A full website for an agricultural business that sells poultry and vegetables and offers farm support.",
        "client": "Nick-J Enterprise", "countries": ["Ghana"], "year": "2026",
        "services": ["website-development"], "industries": ["smes-community", "agriculture-agribusiness"],
        "tools": ["html-css", "javascript", "github"],
        "status": "Live", "cover": "web", "featured": True, "publish": True,
        "link": "https://kumahgeorge208.github.io/client-website/index.html",
        "challenge": (
            "Nick-J Enterprise was growing beyond word of mouth. Customers and partners needed "
            "one place to see what the business sells, how it works and how to get in touch."
        ),
        "built": [
            "A home page with a photo slider and clear calls to action",
            "About, mission and values, plus answers to common questions",
            "Products and services: poultry, vegetables, farm planning and agronomy support",
            "A simple four step explanation of how ordering and support work",
            "News and project pages the business can keep adding to",
            "A matching branded sales receipt for day to day trading",
        ],
        "results": [
            "The business now has a professional address online",
            "Works well on phones, where most customers browse",
            "Brand, website and receipts now look like one company",
        ],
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
        "slug": "nick-j-enterprise-receipt",  # now part of the Nick-J website project
        "title": "Nick-J Enterprise receipt",
        "summary": "A branded sales receipt for a trading business.",
        "client": "Nick-J Enterprise", "countries": ["Ghana"], "year": "2026",
        "services": ["custom-software"], "industries": ["smes-community"],
        "tools": ["excel"],
        "status": "In progress", "cover": "ledger", "featured": False, "publish": False,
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
        "results": ["Clean, confidential data for national policy research", "Strict ethical standards kept throughout"],
    },
    {
        "slug": "ghana-agricultural-decision-support",
        "title": "Ghana Agricultural Decision Support System",
        "summary": "Thirty years of regional crop production, area and yield for Ghana in one dashboard, with a regional map and data export.",
        "client": "FieldBridge Analytics", "countries": ["Ghana"], "year": "2026",
        "services": ["data-analytics-bi", "gis-geospatial"], "industries": ["agriculture-agribusiness", "research-institutions"],
        "tools": ["javascript", "html-css", "chartjs", "leaflet"],
        "status": "Live", "cover": "chart", "featured": True, "publish": True,
        "link": "https://kumahgeorge208.github.io/Ghana-Agricultural-Decision-Support-System./",
        "challenge": (
            "Planners, lenders and agribusinesses ask simple questions: which regions grow the "
            "most maize, is cassava area growing, how has yield changed in ten years? The answers "
            "sit in long national tables that take time to read."
        ),
        "built": [
            "Filters by decade, region and crop group",
            "Headline figures for production, area, yield and agriculture's share of GDP",
            "A regional map and a ranking of regions by output",
            "Production trends and crop mix charts",
            "A data table that exports to Excel",
            "Built on public data from MoFA SRID and FAO",
        ],
        "results": [
            "Regional comparisons in a few clicks instead of a few hours",
            "Free for students, researchers and planners to use",
        ],
    },
    {
        "slug": "west-africa-malaria-intelligence",
        "title": "West Africa Malaria Intelligence System",
        "summary": "Malaria cases and intervention coverage for six West African countries, with a map and a five year projection.",
        "client": "FieldBridge Analytics", "countries": ["Ghana", "Nigeria", "Burkina Faso", "Côte d'Ivoire", "Benin", "Togo"], "year": "2026",
        "services": ["data-analytics-bi", "gis-geospatial"], "industries": ["ngos-development", "research-institutions"],
        "tools": ["javascript", "html-css", "chartjs", "leaflet"],
        "status": "Live", "cover": "chart", "featured": True, "publish": True,
        "link": "https://kumahgeorge208.github.io/West-Africa-Malaria-Intelligence/",
        "challenge": (
            "Malaria figures for the region are published every year, but comparing countries and "
            "following the trend means digging through long reports."
        ),
        "built": [
            "An executive overview with cases and average intervention coverage",
            "Country by country comparison for Nigeria, Ghana, Burkina Faso, Côte d'Ivoire, Benin and Togo",
            "Ten year trends against targets",
            "An incidence map and a five year projection",
            "Built on WHO World Malaria Report data",
        ],
        "results": [
            "The regional picture on one screen",
            "Shows how we would build a dashboard for a health programme",
        ],
    },
    {
        "slug": "gold-export-intelligence",
        "title": "Ghana gold export intelligence portal",
        "summary": "Ten years of Ghana's gold output and export earnings, a live gold price and a map of how gold moves to export.",
        "client": "FieldBridge Analytics", "countries": ["Ghana"], "year": "2026",
        "services": ["data-analytics-bi", "gis-geospatial"], "industries": ["research-institutions"],
        "tools": ["javascript", "html-css", "chartjs", "leaflet", "rest-api"],
        "status": "Live", "cover": "chart", "featured": False, "publish": True,
        "link": "https://kumahgeorge208.github.io/Gold-Export-Intelligence/",
        "challenge": (
            "Gold is Ghana's biggest export, but the numbers on volumes, earnings and the share "
            "from small scale mining are scattered across many publications."
        ),
        "built": [
            "Ten year charts of output volumes against export earnings",
            "Large scale and small scale mining shown separately",
            "A live gold price feed",
            "A map of mining areas, assay centres and export points",
            "A plain summary of how gold exports are regulated",
        ],
        "results": [
            "One place to follow the trend and the flows",
            "A starting point for traceability and compliance work",
        ],
    },
    {
        "slug": "agrilens-dashboard",
        "title": "AgriLens global crop analytics",
        "summary": "World production of maize, cocoa, pineapple, mango and coconut from FAOSTAT, with a producer map and CSV download.",
        "client": "FieldBridge Analytics", "countries": ["West Africa"], "year": "2026",
        "services": ["data-analytics-bi", "data-engineering-automation"], "industries": ["agriculture-agribusiness", "research-institutions"],
        "tools": ["javascript", "html-css", "chartjs", "leaflet", "rest-api"],
        "status": "Live", "cover": "chart", "featured": False, "publish": True,
        "link": "https://kumahgeorge208.github.io/agrilens-dashboard/",
        "challenge": "Exporters and analysts want to know where a crop is grown and how world output is moving, without wrestling with FAOSTAT downloads.",
        "built": [
            "A crop switcher for maize, cocoa, pineapple, mango and coconut",
            "Total world output and the top producing country",
            "A map of the main producing countries",
            "Top five producers and the production trend",
            "Raw data download as CSV",
        ],
        "results": ["Quick answers on global supply for five crops", "Raw data ready for further analysis"],
    },
    {
        "slug": "skypulse-weather",
        "title": "SkyPulse weather platform",
        "summary": "A weather app that finds your location and shows conditions, rain, wind, humidity, UV and pressure.",
        "client": "FieldBridge Analytics", "countries": ["Ghana"], "year": "2026",
        "services": ["custom-software"], "industries": ["agriculture-agribusiness", "smes-community"],
        "tools": ["javascript", "html-css", "chartjs", "rest-api"],
        "status": "Live", "cover": "chart", "featured": False, "publish": True,
        "link": "https://kumahgeorge208.github.io/Weather-Report/",
        "challenge": "Farm managers plan spraying, harvest and field visits around the weather, and they want it in one clean screen.",
        "built": [
            "Automatic location, or search for any town",
            "Current conditions with feels like temperature, wind, humidity and pressure",
            "Rain, wind and humidity charts",
            "UV index and dew point",
            "Daily, weekly and monthly summaries",
        ],
        "results": ["A clean weather view for planning field work", "A base we can connect to farm alerts"],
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
        "results": ["A free public platform anyone can use", "Shows how live data feeds can power a monitoring tool"],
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
        "short": "Outgrower management for farmers, plots, field officers, the crop calendar and farmer loans.",
        "includes": ["A web portal for managers", "An offline app for field officers", "GPS plot mapping and photo proof", "Farmer loans, approvals and repayments", "Dashboards and Excel reports"],
        "for": "Mango, cashew, cocoa, pineapple and other outgrower schemes",
        "projects": ["orchardone"],
        "page": "orchardone/",
    },
    {
        "slug": "custom-systems",
        "name": "A system built for you, hosted your way",
        "short": "We build the system your organisation needs and run it on our cloud, on your domain or on a server in your office.",
        "includes": ["A workshop with your team to agree what is needed", "A web portal, and a phone app if you need one", "Your choice of hosting: our cloud, your domain or your own server", "Training, handover and support"],
        "for": "Organisations whose work no longer fits in spreadsheets",
        "projects": ["orchardone", "frappe-agribusiness-modules", "plot-registration-web-app"],
    },
    {
        "slug": "farmer-connect",
        "name": "Farmer SMS alerts",
        "short": "Text messages to farmers about grades, payments, meetings and advice, sent automatically.",
        "includes": ["A data capture form in KoboCollect or the tool you already use", "Message rules that pick the right text", "SMS gateway setup", "A delivery log and monthly summary"],
        "for": "Outgrower schemes, cooperatives and farmer programmes",
        "projects": ["farmer-sms-notification-system"],
    },
    {
        "slug": "erp-for-agribusiness",
        "name": "ERPNext for agribusiness",
        "short": "ERPNext with farmer, plot, crop cycle and input modules, on your own server.",
        "includes": ["ERPNext v15 installed with HTTPS", "Farmer and crop cycle modules", "Your Excel records moved in", "Staff training and 30 days of support"],
        "for": "Aggregators, processors and commercial farms",
        "projects": ["erpnext-production-deployment", "frappe-agribusiness-modules"],
    },
    {
        "slug": "field-reporting-kit",
        "name": "Field reporting automation",
        "short": "Visit, labour and attendance reports that put themselves together every week.",
        "includes": ["Report templates that match your forms", "Duplicate and error checks", "Reports emailed on a schedule", "A short guide for your team"],
        "for": "Operations and field teams in agriculture and manufacturing",
        "projects": ["weekly-visit-summary-automation", "labour-turnout-report", "production-attendance-report"],
    },
    {
        "slug": "organisation-reporting",
        "name": "Finance and operations reporting",
        "short": "Type in the numbers once and get weekly, monthly and yearly reports on income, expenses, attendance, members, sales or stock.",
        "includes": ["Income and expense reports in your currency", "Attendance, membership or sales reports", "Comparison charts by week, month and year", "Your logo and layout, in Excel or as a web system"],
        "for": "Any organisation that takes its data seriously: NGOs, churches, schools, associations, cooperatives and SMEs",
        "projects": ["church-finance-attendance-reports"],
    },
    {
        "slug": "sme-web-package",
        "name": "Business website and online store",
        "short": "A fast business website, with an online store when you are ready to sell.",
        "includes": ["A website designed for phones first", "An online store if you need one", "Domain, hosting and SSL", "Training to update your own pages"],
        "for": "Small businesses, clinics, farms and organisations",
        "projects": ["nick-j-enterprise-website", "mango-clinic-website", "bagisto-ecommerce-platform"],
    },
    {
        "slug": "mel-data-system",
        "name": "MEL data system",
        "short": "Indicators, digital forms, data checks and a dashboard your funders can read.",
        "includes": ["A review of your indicators", "Digital forms and enumerator training", "A routine for checking data quality", "A Power BI or web dashboard"],
        "for": "Donor funded programmes and NGOs",
        "projects": ["triennial-supplier-assessment", "farmer-surveys-enumerator-training", "west-africa-malaria-intelligence"],
    },
]

# ---------------------------------------------------------------------------
# OrchardOne product page
# ---------------------------------------------------------------------------
ORCHARDONE = {
    "tagline": "Outgrower management, from field to harvest",
    "intro": (
        "One system for your farmers, plots, field officers, crop calendar and farmer loans. "
        "Managers use the web portal. Field officers use the app, and it works with no network."
    ),
    "features": [
        ("Farmers and plots with GPS boundaries", "Register a farmer, then map the plot by walking around it with a phone."),
        ("A crop calendar that creates the tasks", "Set up the season once. Pruning, paclobutrazol, flowering checks and harvest tasks appear for each officer on time."),
        ("An app that works offline", "Officers fill in forms with no network. Everything sends itself when they are back in coverage."),
        ("Photos and GPS on every record", "Each visit carries photos, the time and the location, so you know the work was done."),
        ("Farmer loans from request to repayment", "Input and cash loans with manager approval, repayment schedules and a clear view of what is still owed."),
        ("Dashboards and Excel reports", "Season overview, task progress, plot maps and officer performance. Any report exports to Excel."),
        ("Works for many crops", "Mango, cashew, cocoa, pineapple, citrus and more."),
        ("Your system, your data", "We host it, or it runs on your own domain or your own server."),
    ],
    "brochure": ["orchardone-1.png", "orchardone-2.png", "orchardone-3.png", "orchardone-4.png"],
}

HOSTING = [
    ("We host it", "It runs on a secure cloud server that we look after: backups, HTTPS and updates included. You just log in."),
    ("On your own web address", "It runs on your domain and your cloud account, so the system carries your name and you hold the keys."),
    ("On a server in your office", "We install it on a computer on your premises. It works over your local network, even when the internet is down."),
]

DEMOS = [
    {"name": "Ghana Agricultural Decision Support System", "text": "Regional crop production, area and yield for Ghana with a map and export.", "url": "https://kumahgeorge208.github.io/Ghana-Agricultural-Decision-Support-System./", "project": "ghana-agricultural-decision-support", "cover": "chart"},
    {"name": "West Africa Malaria Intelligence", "text": "Cases, coverage and trends for six West African countries.", "url": "https://kumahgeorge208.github.io/West-Africa-Malaria-Intelligence/", "project": "west-africa-malaria-intelligence", "cover": "chart"},
    {"name": "Nick-J Enterprise website", "text": "A live client website for an agricultural business.", "url": "https://kumahgeorge208.github.io/client-website/index.html", "project": "nick-j-enterprise-website", "cover": "web"},
    {"name": "Gold export intelligence portal", "text": "Ghana's gold output, earnings and export flows.", "url": "https://kumahgeorge208.github.io/Gold-Export-Intelligence/", "project": "gold-export-intelligence", "cover": "chart"},
    {"name": "AgriLens global crop analytics", "text": "World production for five crops from FAOSTAT.", "url": "https://kumahgeorge208.github.io/agrilens-dashboard/", "project": "agrilens-dashboard", "cover": "chart"},
    {"name": "SkyPulse weather", "text": "Local weather, rain, wind and UV in one screen.", "url": "https://kumahgeorge208.github.io/Weather-Report/", "project": "skypulse-weather", "cover": "chart"},
    {"name": "AgriIntel Africa", "text": "Food security indicators from the World Bank and FAOSTAT.", "url": "https://kumahgeorge208.github.io/AgriIntel-Africa", "project": "agriintel-africa", "cover": "map"},
    {"name": "Ghana Forestry Watch", "text": "Forest cover, concessions and compliance in Ghana.", "url": "https://kumahgeorge208.github.io/GHANA-FORESTRY-WATCH", "project": "ghana-forestry-watch", "cover": "map"},
]

# ---------------------------------------------------------------------------
# 7. About
# ---------------------------------------------------------------------------
ABOUT = {
    "intro": (
        "FieldBridge Analytics is a data and software practice in Accra, started by George Kumah. "
        "We help organisations collect good data, make sense of it and build the systems that run on it."
    ),
    "story": [
        "I started out analysing daily production and yield figures at a fruit processing company in the Eastern Region. After that I worked on national research on youth employment with the International Growth Centre and the Youth Employment Agency, collecting and checking survey data in communities across Ghana.",
        "Since 2022 I have worked on data systems for agricultural supply chains in Ghana, Côte d'Ivoire and Burkina Faso: designing surveys, training enumerators, building data pipelines and the dashboards managers use to make decisions.",
        "Along the way I kept seeing the same gap. Good work happens in the field, but the data gets lost, duplicated or stuck in a spreadsheet before it reaches the people who need it. FieldBridge is my answer to that. We build the bridge between the field and the office.",
    ],
    "timeline": [
        ("2016 to 2019", "Higher National Diploma, Mathematics and Statistics, Accra Technical University"),
        ("2019 to 2020", "Production data analyst, fruit processing, Eastern Region"),
        ("2021 to 2022", "Research data analyst, International Growth Centre and Youth Employment Agency"),
        ("2021 to 2023", "Bachelor of Commerce (Finance), University of Cape Coast"),
        ("2022 to now", "Data strategy and analytics, agricultural supply chains in West Africa"),
        ("2024 to 2025", "MSc Social Science Data Management and Analysis, University of Cape Coast"),
        ("2026", "FieldBridge Analytics founded and OrchardOne launched"),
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
        ("We start in the field", "We design for the enumerator holding a phone in the rain, not only for the analyst at a desk."),
        ("The numbers have to add up", "Every total reconciles. If a farmer holds two certificates, we say so instead of counting them twice."),
        ("You own what we build", "We use tools you can keep running: open source ERP, your own cloud account, your own Google Drive."),
        ("Your team should not need us forever", "Every project ends with training and a short guide."),
    ],
}

STATS = [
    ("6+", "years working with field and business data"),
    ("3", "countries: Ghana, Côte d'Ivoire, Burkina Faso"),
    ("10+", "live dashboards, apps and websites you can open today"),
    ("2,000+", "farmers reached by automated SMS"),
    ("20+", "enumerators and field officers trained"),
]

PROCESS = [
    ("Collect", "Good questions, the right sample and a trained field team. Consent and checks are built in from day one."),
    ("Clean", "Duplicates removed, names matched and every record checked, so a number means the same thing everywhere."),
    ("Connect", "Field data joined with finance, production and outside sources in one place."),
    ("Decide", "A dashboard, a report or an alert in front of the person who has to act on it."),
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
