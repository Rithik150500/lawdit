"""
Setup configuration for lawdit package
"""
from setuptools import setup, find_packages
import pathlib

here = pathlib.Path(__file__).parent.resolve()

# Get the long description from the README file
long_description = (here / "README.md").read_text(encoding="utf-8")

setup(
    name="lawdit",
    version="0.1.0",
    description="Legal Risk Analysis System using Deep Agents",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Rithik150500/lawdit",
    author="Rithik150500",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Legal Industry",
        "Topic :: Office/Business :: Legal",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    keywords="legal, due diligence, risk analysis, ai agents, document analysis",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
    install_requires=[
        "langchain-core>=0.1.0",
        "deepagents>=0.1.0",
        "google-auth==2.25.2",
        "google-auth-oauthlib==1.2.0",
        "google-auth-httplib2==0.2.0",
        "google-api-python-client==2.111.0",
        "pdf2image==1.16.3",
        "Pillow==10.1.0",
        "openai==1.6.1",
        "python-dotenv==1.0.0",
        "tqdm==4.66.1",
        "requests==2.31.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
            "black>=23.0",
            "flake8>=6.0",
            "mypy>=1.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "lawdit=lawdit.legal_risk_analysis_agent:main",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/Rithik150500/lawdit/issues",
        "Source": "https://github.com/Rithik150500/lawdit",
    },
)
