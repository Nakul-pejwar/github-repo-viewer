<div align="center">

# <img src="https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png" width="32" height="32" alt=""/> GitHub Repo Viewer

[![Python](https://img.shields.io/badge/python-3.6%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge)](https://github.com/yourusername/github-repo-viewer/pulls)
[![Made with Love](https://img.shields.io/badge/made%20with-%E2%9D%A4-red?style=for-the-badge)](https://github.com/yourusername/github-repo-viewer)

### *A lightweight CLI tool to fetch and display GitHub repositories for any user*

</div>

---

## Features

- Fetch all public repositories for any GitHub username
- Clean, readable CLI output
- Error handling for invalid usernames or API failures
- Minimal dependencies — just pure Python

## Requirements

- **Python 3.6+**
- `requests` library

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/github-repo-viewer.git
cd github-repo-viewer

# Install dependencies
pip install -r requirement.txt
```

## Usage

```bash
python app.py
```

You'll be prompted to enter a GitHub username:

```
Enter your Github username: octocat
Repositories of user 'octocat':
- Hello-World
- Spoon-Knife
- ...
```

## Example Output

```
Enter your Github username: google
Repositories of user 'google':
- brotli
- googletest
- leveldb
- material-design-icons
- ...
```

## Project Structure

```
github-repo-viewer/
├── app.py            # Main application entry point
├── requirement.txt   # Python dependencies
├── README.md         # You are here
└── LICENSE           # MIT License
```

## Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

<div align="center">
  <sub>Built with ❤️ using Python & GitHub API</sub>
</div>
