# FieldBridge Analytics website

Website for FieldBridge Analytics, a data and software consultancy in Accra, Ghana.

* **docs/** is the finished website. GitHub Pages publishes this folder.
* **src/** holds the files you edit: text, projects, colours and code.

No WordPress, no database and no plugins.

Live address on GitHub Pages: https://kumahgeorge208.github.io/fieldbridge-analytics/

The logo files are in `src/static/img/brand/`: `logo.svg` (vector, for print and design), `logo-512.png` (transparent background) and the original sign photo.

---

## Part A: Put the site on GitHub and make it live (VS Code)

### 1. Install the tools (one time)
1. **Git:** download it from https://git-scm.com/downloads and install it with the default options. Restart your computer afterwards.
2. **VS Code:** download it from https://code.visualstudio.com and install it.
3. **Python 3** (optional, only for previewing on your own computer): https://www.python.org/downloads. On Windows, tick "Add Python to PATH".
4. Open VS Code, open a terminal with **Terminal > New Terminal**, and run these three commands, one at a time:
   ```
   git config --global user.name "George Kumah"
   git config --global user.email "kumahgeorge208@gmail.com"
   git config --global init.defaultBranch main
   ```
   If you get an error that `git` is not recognised, Git is not installed yet, or VS Code was open while you installed it. Close VS Code and open it again.

### 2. Create the folder and unzip
1. Create a folder named `fieldbridge-analytics`, for example in Documents.
2. Unzip `FieldBridge-Analytics-Website.zip` into that folder.
3. Open the folder and check that you see `docs`, `src` and `README.md` **directly inside it**. If you see another folder inside instead, open that one; it is the project folder.
4. In VS Code, choose **File > Open Folder**, select `fieldbridge-analytics` and click **Select Folder**. If VS Code asks "Do you trust the authors?", click **Yes, I trust the authors**.
5. In the left panel you should now see `.github`, `docs`, `src`, `.gitignore` and `README.md`.

### 3. Publish to GitHub
1. Click the **Source Control** icon in the left bar (three dots joined by lines), or press Ctrl+Shift+G (Cmd+Shift+G on Mac).
2. Click the blue **Publish to GitHub** button.
3. When VS Code asks to sign in to GitHub, click **Allow**. Your browser opens. Sign in as kumahgeorge208 and click **Authorize Visual Studio Code**, then return to VS Code.
4. Choose **Publish to GitHub public repository**. The name box shows `fieldbridge-analytics`. Keep that exact name and press Enter.
5. When VS Code shows a list of files to include, leave them all ticked and click **OK**.
6. Wait for "Successfully published the ... repository to GitHub", then click **Open on GitHub**.

If you don't see a **Publish to GitHub** button, do this instead: create an empty **public** repository named `fieldbridge-analytics` at https://github.com/new (don't add a README). Then run these commands in the VS Code terminal:
```
git init
git add .
git commit -m "FieldBridge Analytics website"
git branch -M main
git remote add origin https://github.com/kumahgeorge208/fieldbridge-analytics.git
git push -u origin main
```

### 4. Turn on GitHub Pages
1. On your repository page, click **Settings** (top right), then **Pages** in the left menu.
2. Under **Build and deployment**, find **Source** and choose **GitHub Actions**. There is no save button; the choice saves by itself.
3. Click the **Actions** tab at the top of the repository. You will see a run named "Build and publish website". The first run usually failed (red cross), because Pages was not switched on yet. This is normal.
4. Click that run, then click **Re-run all jobs** (top right) and confirm. If there is no run at all, click **Build and publish website** on the left, then **Run workflow > Run workflow**.
5. Wait for the green tick (about 1 to 2 minutes). Your site is live at **https://kumahgeorge208.github.io/fieldbridge-analytics/**
6. Optional: on the repository's main page, click the gear next to **About**, tick **Use your GitHub Pages website** and click **Save changes**. The link then shows at the top of the repository.

### 5. Switch on the contact form (one time)
1. Open your live site, go to **Contact** and send yourself a test message.
2. In Gmail, look for an email from FormSubmit titled "Action Required: Activate FormSubmit". Check Spam and the Promotions tab too.
3. Click **Activate Form**. From then on, every enquiry arrives in your inbox.

### 6. Update the site later
Every change you send to GitHub rebuilds and republishes the site by itself in about 2 minutes. You can watch it in the **Actions** tab, where a green tick means it is live.

* **From VS Code:** first click **Sync Changes** (or the circular arrows at the bottom left) to pull in anything you changed on github.com. Edit files in `src/`, then in **Source Control** type a short message such as "Update phone number", click **Commit**, then **Sync Changes**.
* **From github.com, on a computer or phone:** open a file such as `src/content.py`, click the pencil icon, make your change and click **Commit changes**.
* **Preview on your computer before publishing (optional):** in the terminal, run `cd src`, then `python build.py` (`python3` on Mac), then `cd ..`. Open `docs/index.html` in your browser.

---

## Updating a site you already published

When you get a new version of the project as a zip:
1. In VS Code, click **Sync Changes** (or the circular arrows at the bottom left) to bring in anything you changed on github.com.
2. In File Explorer or Finder, open your `fieldbridge-analytics` folder and delete the `docs` and `src` folders. Leave the hidden `.git` folder alone.
3. Copy `docs`, `src`, `.github`, `.gitignore` and `README.md` from the new zip into your folder. Replace any files when asked.
4. In VS Code, open **Source Control**. Type a message such as "Website update", click **Commit**, then **Sync Changes**.
5. Wait for the green tick in the **Actions** tab, then refresh the site with Ctrl+F5.

## Part B: Add photos (from the GitHub website or VS Code)

There are three photo folders. Upload a photo to any of them and the site updates by itself in about 2 minutes. Large phone photos are resized and compressed automatically, so you can upload them straight from your phone.

**How to upload on github.com:**
1. Open your repository and go into the folder, for example `src/static/img/gallery`.
2. Click **Add file > Upload files**.
3. Drag your photos in (or choose them on your phone), then click **Commit changes**.
4. Wait for the green tick in the **Actions** tab, then refresh your site.

To remove a photo, open it on GitHub, click the **...** menu, choose **Delete file**, and commit.

| Folder | What it does | File name |
|---|---|---|
| `src/static/img/gallery/` | Every photo here appears on a **Gallery** page. The page and its footer link appear automatically once there is at least one photo. | Anything. The file name becomes the caption, so `enumerator-training-koforidua-2026.jpg` shows as "Enumerator training koforidua 2026". |
| `src/static/img/projects/` | Replaces a project's drawn cover with your photo, on the Work page and on the project's own page. | The project's web address name, for example `farmer-sms-notification-system.jpg`. It is the last part of the project page link. |
| `src/static/img/photos/` | Fills the fixed photo spots across the site (portrait, home page, services, industries). | The exact names in the table below. Upper or lower case does not matter, and JPG, JPEG, PNG and WEBP all work. |

Every spot already has an image: laptop and phone screen mockups built in code (not AI generated) from `src/tools/mockups.py`. A photo you upload with the same file name replaces the mockup.

To regenerate the mockups after you change their text (optional, on your computer):
```
pip install playwright pillow
python -m playwright install chromium
cd src
python tools/mockups.py
```

| File name | Where it shows | Shape and size |
|---|---|---|
| george-kumah.jpg | About page | Portrait, 1200 × 1500 |
| field-team.jpg | Home page | Portrait, 1200 × 1500 |
| training-session.jpg | About page | Landscape, 1800 × 1200 |
| industry-agriculture.jpg, industry-ngo.jpg, industry-research.jpg, industry-sme.jpg | Industry pages and home | Wide, 2400 × 1030 |
| service-research-surveys-mel.jpg, service-data-analytics-bi.jpg, service-data-engineering-automation.jpg, service-erp-systems.jpg, service-custom-software.jpg, service-website-development.jpg, service-cloud-devops.jpg, service-gis-geospatial.jpg, service-training-capacity-building.jpg | Each service page | Portrait, 1200 × 1500 |
| orchardone-hero.jpg, orchardone-field.jpg, orchardone-portal.jpg | OrchardOne page and home | Landscape, 1800 × 1200 |

Get permission from anyone who can be recognised in a photo, and never show farmer names, ID numbers or other personal data.

---

## Part C: Editing content

All the text is in `src/content.py`:
* **Phone numbers, email and links:** the `SITE` block at the top.
* **Add a project:** copy a project block and give it a new `slug` (lower case, words joined with hyphens).
* **Hide a project:** set `"publish": False`.
* **Show a project on the home page:** set `"featured": True`. The home page shows the first five featured projects.
* **Add an article:** add a block to `ARTICLES`.
* **Colours:** edit the variables at the top of `src/static/css/style.css`. The main ones are `--bg` (dark green), `--lime` (yellow green) and `--sun` (logo orange).
* **OrchardOne page:** the `ORCHARDONE` block. Brochure images are in `src/static/img/brand/`.
* **Hosting options text:** the `HOSTING` block.

---

## Part D: When you buy a domain

**Option 1: keep GitHub Pages (free hosting) and add your domain**
1. In `src/content.py`, set `"url": "https://yourdomain.com"` and rebuild.
2. On GitHub, go to **Settings > Pages > Custom domain**, enter `yourdomain.com` and save.
3. At your domain seller, add these DNS records:
   * Four `A` records for `@`: 185.199.108.153, 185.199.109.153, 185.199.110.153 and 185.199.111.153
   * A `CNAME` record for `www` pointing to `kumahgeorge208.github.io`
4. After the domain connects, tick **Enforce HTTPS** on the same Pages screen.

**Option 2: move to cPanel hosting**
1. In `src/content.py`, set `"url"` to your domain and `"form": "php"`, then rebuild.
2. In `src/static/contact.php`, set `FROM_EMAIL` to an address on your domain (for example noreply@yourdomain.com).
3. Upload everything inside `docs/` to `public_html`, including the hidden `.htaccess` file, and turn on free SSL.
