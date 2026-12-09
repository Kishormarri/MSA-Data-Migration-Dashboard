# 📊 MSA Project — SAP Data Migration Dashboard Suite

A high-performance, interactive, client-side analytics and table reconciliation platform built for the **MSA Project** SAP Data Migration cycles (DM1, DM2, DM3).

> **Current phase: Mock 0 only.** Only the Mock 0 dashboard (`MSA_DM1_Dashboard.html`) and the summary are visible. DM2/DM3 are hidden from the UI; their dashboard files remain in the folder but are not linked. To re-enable, add their entries back to the `CYCLES` array in `MSA_CrossCycle_Summary.html` and restore the nav links.

---

## 🌟 Key Features

- **Cross-Cycle Executive Summary (`MSA_CrossCycle_Summary.html`)**:
  - **Business View**: Executive RAG Scorecards, overall record throughput, high-level risk indicators, management callouts.
  - **Technical View**: Deep reconciliation breakdown, Table-by-Table comparison across all cycles, variance tracking.
  - **Performance View**: Cycle execution timings, record loading throughput per hour/second, and pipeline efficiency.
- **Detailed Cycle Dashboards (`MSA_DM1_Dashboard.html`, `MSA_DM2_Dashboard.html`, `MSA_DM3_Dashboard.html`)**:
  - Drag-and-drop / manual file upload for **Reference List (`REF`)** and combined **Export/Import (`EXP/IMP`)** Excel / CSV / TXT files.
  - Smart automatic column detection (`TABLE_NAME`, `SOURCE_COUNT`, `TARGET_COUNT`, `NUMBER OF RECORDS`, etc.).
  - Instant client-side reconciliation:
    - Matched vs Unmatched Tables
    - Source vs Export record delta
    - Target vs Import record delta
    - Discrepancy isolation & drill-down metrics
  - Real-time search, multi-criteria filtering, and one-click **Excel Export**.
- **Dual Data Integration Modes**:
  1. **Manual Mode**: Drag & drop or browse files directly in the browser (zero server dependency).
  2. **Automated Mode**: Connect to local folders, shared drives, or synced SharePoint / OneDrive directories via the lightweight Python Bridge.

---

## 📁 Repository Structure

```text
msa_dashboard/
├── index.html                    # GitHub Pages portal entry point
├── MSA_CrossCycle_Summary.html   # Master Executive Cross-Cycle Dashboard
├── MSA_DM1_Dashboard.html        # Cycle 1 Detailed Table Comparison
├── MSA_DM2_Dashboard.html        # Cycle 2 Detailed Table Comparison
├── MSA_DM3_Dashboard.html        # Cycle 3 Detailed Table Comparison
├── file_watcher_bridge.py        # Local Python Bridge for auto-loading
├── launch_dashboard.py           # 1-Click local server & browser launcher
├── config.json                   # Project configuration & SharePoint paths
├── .gitignore                    # Clean Git configuration
└── README.md                     # Project documentation
```

---

## 🚀 How to Run Locally

### Option 1: Direct Browser (Zero Installation)
Simply double-click `MSA_CrossCycle_Summary.html` or any cycle dashboard (`MSA_DM1_Dashboard.html`, etc.) in Google Chrome, Microsoft Edge, or Firefox.

### Option 2: 1-Click Launcher (With Auto-Load Bridge)
```bash
# 1. Install dependencies (first time only)
pip install flask flask-cors

# 2. Launch dashboard and bridge
python launch_dashboard.py
```
This automatically starts:
- Static Web Server on `http://localhost:5003`
- File Watcher Bridge on `http://localhost:5002`
- Opens your browser to `http://localhost:5003/MSA_CrossCycle_Summary.html`

---

## ☁️ Deploying to GitHub / GitHub Pages

1. **Initialize Git in the `msa_dashboard` folder**:
   ```bash
   cd msa_dashboard
   git init
   git add .
   git commit -m "Initial commit of MSA Data Migration Dashboard Suite"
   ```

2. **Push to your GitHub repository**:
   ```bash
   git branch -M main
   git remote add origin https://github.com/YOUR_ORGANIZATION/MSA_Data_Migration_Dashboard.git
   git push -u origin main
   ```

3. **Enable GitHub Pages**:
   - Go to your repository on GitHub.
   - Click **Settings** &rarr; **Pages** (under Code and automation).
   - Under **Build and deployment** &rarr; **Source**, select **Deploy from a branch**.
   - Select the `main` branch and `/ (root)` folder, then click **Save**.
   - Your live dashboard URL will be available at: `https://YOUR_ORGANIZATION.github.io/MSA_Data_Migration_Dashboard/`

---

## 📑 File Format Specifications

### 1. Reference Table List File (`REF`)
Accepted formats: `.xlsx`, `.xls`, `.csv`, `.txt`
Expected columns (auto-detected):
- Table Name: `TABLE_NAME`, `TABLENAME`, `TABLE`, `OBJECT_NAME`
- Source Record Count: `SOURCE_COUNT`, `SRC_COUNT`, `SOURCE`, `SOURCE_RECORDS`
- Target Record Count: `TARGET_COUNT`, `TGT_COUNT`, `TARGET`, `TARGET_RECORDS`

### 2. Export / Import File (`EXP / IMP`)
Accepted formats: `.xlsx`, `.xls`, `.csv`, `.txt`
Expected columns:
- Table Name: `TABLE_NAME`, `TABLENAME`, `TABLE`
- Record Type: `TYPE` (containing values `EXP` for Export or `IMP` for Import)
- Record Count: `NUMBER OF RECORDS`, `RECORD_COUNT`, `COUNT`, `RECORDS`

---

## 🔗 Adding SharePoint / OneDrive Links Later

To link your SharePoint synced paths or network drives:
1. Open `config.json` and configure `ref_path` and `exp_path` to point to your local SharePoint synced folder (e.g. `C:\Users\Username\Company\MSA_Project - Documents\DM1`).
2. Run `python file_watcher_bridge.py`.
3. In the dashboard UI, click **⚡ Auto-Load** &rarr; **Save Paths** &rarr; **Load Both Files Now**.
