# 🤖 AI Code Reviewer

A sleek, modern web application that uses Google's Gemini AI to provide intelligent code reviews. Built with Flask and featuring a stunning dark-themed UI.

![AI Code Reviewer](https://img.shields.io/badge/AI-Code%20Reviewer-7c3aed?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0.0-black?style=for-the-badge&logo=flask)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

## ✨ Features

- 🎨 **Premium Dark UI** - Beautiful, minimalistic interface with "Dark Antigravity" theme
- 🔍 **AI-Powered Analysis** - Leverages Google Gemini 2.5 Flash for intelligent code reviews
- 🐛 **Bug Detection** - Identifies critical issues and errors in your code
- ⚡ **Performance Optimization** - Suggests improvements for better code quality
- 🔒 **Security Analysis** - Highlights potential vulnerabilities
- 📝 **Code Refactoring** - Provides improved versions of your code
- 💻 **Syntax Highlighting** - Beautiful code display with Highlight.js
- 📋 **Copy to Clipboard** - Easy code copying with one click
- 🎯 **Real-time Analysis** - Instant feedback on your code

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://ai.google.dev/))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/a-kkuuu/AI-CODE-REVEIWER.git
   cd AI-CODE-REVEIWER
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   
   Navigate to `http://localhost:5000`

## 📖 Usage

1. **Paste Your Code** - Copy and paste your code into the left panel
2. **Click Analyze** - Hit the "Analyze Code" button
3. **Review Results** - Get instant AI-powered feedback with:
   - Bugs & Errors
   - Optimization suggestions
   - Security vulnerabilities
   - Refactored code

## 🛠️ Tech Stack

- **Backend**: Flask 3.0.0
- **AI**: Google Gemini 2.5 Flash
- **Frontend**: 
  - HTML5
  - Tailwind CSS
  - JavaScript (ES6+)
- **Libraries**:
  - Marked.js (Markdown rendering)
  - Highlight.js (Syntax highlighting)
  - Lucide Icons (Beautiful icons)

## 📁 Project Structure

```
AI-CODE-REVEIWER/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (not in repo)
├── .gitignore            # Git ignore rules
├── templates/
│   └── index.html        # Main UI template
└── README.md             # This file
```

## 🎨 UI Features

- **Dark Antigravity Theme** - Professional color scheme
- **Responsive Design** - Works on all screen sizes
- **Smooth Animations** - Polished micro-interactions
- **Custom Scrollbars** - Sleek, minimal scrollbars
- **Icon Integration** - Lucide icons for visual clarity
- **Code Highlighting** - GitHub Dark theme for code blocks

## 🔒 Security

- API keys are stored in environment variables
- `.env` file is excluded from version control
- Input validation on all endpoints
- Error handling for API failures

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Akriti Kumari**

- GitHub: [@a-kkuuu](https://github.com/a-kkuuu)

## 🙏 Acknowledgments

- Google Gemini AI for powering the code analysis
- Flask community for the excellent web framework
- All contributors and users of this project

## 📧 Support

If you have any questions or need help, please open an issue on GitHub.

---

<div align="center">
  Made with ❤️ by Akriti Kumari
  <br>
  © 2026 All rights reserved
</div>
