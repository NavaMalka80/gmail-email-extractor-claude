# Gmail Email Extractor with Claude Code

**Automated Gmail extraction tool with Claude Code Agent integration for CSV export with full Hebrew and Unicode support.**

## 🚀 Features

- **Claude Code Agent Integration**: Works seamlessly with Claude Code's specialized email-csv-extractor agent
- **Hebrew Language Support**: Full UTF-8 with BOM encoding for Hebrew characters in CSV and Excel
- **Excel-Compatible CSV**: Professional CSV files that open perfectly in Microsoft Excel on Windows
- **OAuth 2.0 Authentication**: Secure Gmail API access with persistent token storage
- **Automated Extraction**: Extract last N emails with a simple command
- **Verification Tools**: Built-in encoding and content validation scripts
- **Windows-Optimized**: CRLF line endings and UTF-8 BOM for perfect Excel compatibility

## 📋 Requirements

- Python 3.8+
- Gmail API credentials (OAuth 2.0)
- Virtual environment (.venv)
- Required packages (see requirements.txt)

## 🔧 Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Agent-GMail.git
cd AI-Agent-GMail
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Gmail API Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Gmail API
4. Create OAuth 2.0 credentials (Desktop Application)
5. Download the JSON credentials file
6. Create a `private/` directory and save credentials as `private/client_secret_*.json`

```bash
mkdir private
# Place your credentials file in private/
```

## 🎯 Usage

### Using with Claude Code (Recommended)

The easiest way to use this tool is through Claude Code's email-csv-extractor agent:

1. **Launch Claude Code** in the project directory

2. **Request Email Extraction**:
   ```
   Extract the last 3 emails I received via @email-csv-extractor
   ```

3. **Claude Code Agent Will**:
   - Authenticate with Gmail API (first time only)
   - Fetch your last 3 received emails
   - Export to `csv/emails_export.csv` with proper encoding
   - Verify Hebrew character support
   - Confirm Excel compatibility

### Manual Usage

You can also run the scripts directly:

```bash
# Extract emails
python fetch_emails.py

# Verify encoding
python check_encoding.py

# View CSV content
python verify_csv.py
```

### First Run Authentication

On first execution:
1. Browser window opens automatically
2. Log in to your Google account
3. Grant Gmail read-only permissions
4. Token saved to `private/token.json` for future use

## 🤖 Claude Code Agent Workflow

### Complete Extraction Workflow

1. **Start Claude Code**:
   ```bash
   claude
   ```

2. **Request Email Extraction**:
   ```
   Extract via @email-csv-extractor the last 3 emails that I received
   ```

3. **Agent Actions** (Automatic):
   - ✅ Authenticates with Gmail API
   - ✅ Fetches last 3 received emails
   - ✅ Extracts: Date, From, To, Subject, Body
   - ✅ Creates CSV with UTF-8 BOM encoding
   - ✅ Saves to `csv/emails_export.csv`
   - ✅ Verifies Hebrew character support
   - ✅ Confirms Windows/Excel compatibility

4. **View Results**:
   - Open `csv/emails_export.csv` in Excel
   - All Hebrew text displays correctly
   - No import wizard needed

## 📸 Screenshots

### 1. Claude Code Request
![Claude Code Email Extraction Request](screenshots/01-claude-request.png)
*Requesting email extraction through Claude Code with the @email-csv-extractor agent*

### 2. Agent Processing
![Agent Working](screenshots/02-agent-processing.png)
*Claude Code agent authenticating and fetching emails from Gmail API*

### 3. Extraction Complete
![Extraction Results](screenshots/03-extraction-complete.png)
*Agent confirmation showing successful extraction with Hebrew support verification*

### 4. CSV in Excel
![Excel Output with Hebrew](screenshots/04-excel-output.png)
*Exported CSV opened in Microsoft Excel showing Hebrew text properly rendered*

### 5. File Structure
![Project Files](screenshots/05-file-structure.png)
*Project directory showing organized file structure with csv/ and private/ folders*

## 📁 File Structure

```
AI-Agent-GMail/
│
├── .venv/                      # Virtual environment
├── private/                    # Credentials (gitignored)
│   ├── client_secret_*.json   # OAuth 2.0 credentials
│   └── token.json             # Cached authentication token
│
├── csv/                        # CSV output directory
│   └── emails_export.csv      # Exported emails
│
├── screenshots/                # README screenshots
│   ├── 01-claude-request.png
│   ├── 02-agent-processing.png
│   ├── 03-extraction-complete.png
│   ├── 04-excel-output.png
│   └── 05-file-structure.png
│
├── fetch_emails.py            # Main extraction script
├── check_encoding.py          # Encoding validator
├── verify_csv.py              # CSV content viewer
│
├── requirements.txt           # Python dependencies
├── .gitignore                # Git ignore rules
├── .env.example              # Environment template
└── README.md                  # This file
```

## 📊 Output Format

### CSV Structure

| Field   | Description                          | Example                           |
|---------|--------------------------------------|-----------------------------------|
| Date    | Email timestamp                      | Sun, 19 Oct 2025 19:03:41 +0000  |
| From    | Sender email and display name        | John Doe <john@example.com>      |
| To      | Recipient email and display name     | me@gmail.com                      |
| Subject | Email subject line                   | Meeting reminder / כותרת בעברית   |
| Body    | Email body (limited to 500 chars)    | Please join the meeting...        |

### Encoding Specifications

- **Character Encoding**: UTF-8 with BOM (Byte Order Mark)
- **BOM Bytes**: EF BB BF (at file start)
- **Line Endings**: CRLF (Windows compatible)
- **Field Delimiter**: Comma (,)
- **Text Qualifier**: Double quotes (")
- **Quote Escaping**: Doubled quotes ("")

## 🎨 Features

### Hebrew Language Support
- Full UTF-8 support for Hebrew characters
- UTF-8 BOM for automatic Excel recognition
- Proper right-to-left (RTL) text handling
- Mixed Hebrew/English content support
- Emoji and special Unicode character support

### Excel Compatibility
- ✅ **Windows Excel**: Opens directly without import wizard
- ✅ **No Manual Config**: No encoding selection needed
- ✅ **Hebrew Characters**: Display correctly immediately
- ✅ **Right-to-Left Text**: Proper rendering
- ✅ **Special Characters**: Full Unicode support

### Claude Code Integration
- Works with specialized `email-csv-extractor` agent
- Automatic authentication handling
- Smart error detection and recovery
- Real-time progress updates
- Comprehensive verification and reporting

## 🔧 Troubleshooting

### Common Issues

1. **Authentication Failed**:
   - Check credentials file in `private/` directory
   - Ensure Gmail API is enabled in Google Cloud Console
   - Verify OAuth consent screen is configured

2. **Hebrew Characters Show as Gibberish**:
   - File is correctly encoded with UTF-8 BOM
   - Open with Excel (not Notepad)
   - Run `python check_encoding.py` to verify
   - Console output may show errors, but CSV file is correct

3. **Token Expired**:
   - Delete `private/token.json`
   - Re-run script to re-authenticate
   ```bash
   rm private/token.json
   python fetch_emails.py
   ```

4. **CSV Not in csv/ Folder**:
   - Ensure you're using updated `fetch_emails.py`
   - Script automatically creates `csv/` directory
   - Check file permissions

### Debug Mode

Enable verbose output:

```bash
# Windows
set DEBUG=1
python fetch_emails.py

# macOS/Linux
export DEBUG=1
python fetch_emails.py
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- Built with [Gmail API](https://developers.google.com/gmail/api)
- Uses Google OAuth 2.0 for authentication
- Developed with assistance from [Claude Code](https://claude.com/claude-code)
- Integrated with Claude Code's specialized agents

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Made with ❤️ and Claude Code**
