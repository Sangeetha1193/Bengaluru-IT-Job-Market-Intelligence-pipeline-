{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "9e4a3e8a-e5b5-4b5e-9aa0-f7510eb350ef",
   "metadata": {
    "collapsed": true,
    "jupyter": {
     "outputs_hidden": true
    },
    "scrolled": true
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Collecting python-jobspy\n",
      "  Downloading python_jobspy-1.5.0-py3-none-any.whl.metadata (15 kB)\n",
      "Requirement already satisfied: pandas in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (2.3.3)\n",
      "Collecting pandas\n",
      "  Downloading pandas-3.1.2-cp313-cp313-win_amd64.whl.metadata (16 kB)\n",
      "Requirement already satisfied: beautifulsoup4>=4.12.2 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from python-jobspy) (4.13.5)\n",
      "Collecting curl_cffi>=0.16.2 (from python-jobspy)\n",
      "  Downloading curl_cffi-0.17.0-cp310-abi3-win_amd64.whl.metadata (19 kB)\n",
      "Collecting markdownify>=1.1.0 (from python-jobspy)\n",
      "  Downloading markdownify-1.2.4-py3-none-any.whl.metadata (10 kB)\n",
      "Requirement already satisfied: pydantic>=2.3.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from python-jobspy) (2.12.4)\n",
      "Requirement already satisfied: requests>=2.31.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from python-jobspy) (2.32.5)\n",
      "Requirement already satisfied: numpy>=2.0.2 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from pandas) (2.3.5)\n",
      "Requirement already satisfied: python-dateutil>=2.9.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from pandas) (2.9.0.post0)\n",
      "Requirement already satisfied: tzdata in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from pandas) (2025.2)\n",
      "Requirement already satisfied: soupsieve>1.2 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from beautifulsoup4>=4.12.2->python-jobspy) (2.5)\n",
      "Requirement already satisfied: typing-extensions>=4.0.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from beautifulsoup4>=4.12.2->python-jobspy) (4.15.0)\n",
      "Collecting cffi>=2.1.1 (from curl_cffi>=0.16.2->python-jobspy)\n",
      "  Downloading cffi-2.1.1-cp313-cp313-win_amd64.whl.metadata (2.6 kB)\n",
      "Collecting certifi>=2026.10.19 (from curl_cffi>=0.16.2->python-jobspy)\n",
      "  Using cached certifi-2026.11.20-py3-none-any.whl.metadata (2.5 kB)\n",
      "Requirement already satisfied: pycparser in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from cffi>=2.1.1->curl_cffi>=0.16.2->python-jobspy) (2.23)\n",
      "Requirement already satisfied: annotated-types>=0.6.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from pydantic>=2.3.0->python-jobspy) (0.6.0)\n",
      "Requirement already satisfied: pydantic-core==2.41.5 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from pydantic>=2.3.0->python-jobspy) (2.41.5)\n",
      "Requirement already satisfied: typing-inspection>=0.4.2 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from pydantic>=2.3.0->python-jobspy) (0.4.2)\n",
      "Requirement already satisfied: six>=1.5 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from python-dateutil>=2.9.0->pandas) (1.17.0)\n",
      "Requirement already satisfied: charset_normalizer<4,>=2 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from requests>=2.31.0->python-jobspy) (3.4.4)\n",
      "Requirement already satisfied: idna<4,>=2.5 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from requests>=2.31.0->python-jobspy) (3.11)\n",
      "Requirement already satisfied: urllib3<3,>=1.21.1 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from requests>=2.31.0->python-jobspy) (2.5.0)\n",
      "Downloading python_jobspy-1.5.0-py3-none-any.whl (74 kB)\n",
      "Downloading pandas-3.1.2-cp313-cp313-win_amd64.whl (10.7 MB)\n",
      "   ---------------------------------------- 0.0/10.7 MB ? eta -:--:--\n",
      "   -- ------------------------------------- 0.8/10.7 MB 4.9 MB/s eta 0:00:03\n",
      "   ---------------- ----------------------- 4.5/10.7 MB 13.5 MB/s eta 0:00:01\n",
      "   ----------------- ---------------------- 4.7/10.7 MB 9.9 MB/s eta 0:00:01\n",
      "   ------------------- -------------------- 5.2/10.7 MB 7.0 MB/s eta 0:00:01\n",
      "   --------------------- ------------------ 5.8/10.7 MB 6.7 MB/s eta 0:00:01\n",
      "   --------------------------- ------------ 7.3/10.7 MB 6.3 MB/s eta 0:00:01\n",
      "   ----------------------------------- ---- 9.4/10.7 MB 6.9 MB/s eta 0:00:01\n",
      "   ---------------------------------------  10.5/10.7 MB 6.8 MB/s eta 0:00:01\n",
      "   ---------------------------------------- 10.7/10.7 MB 6.4 MB/s  0:00:01\n",
      "Downloading curl_cffi-0.17.0-cp310-abi3-win_amd64.whl (2.1 MB)\n",
      "   ---------------------------------------- 0.0/2.1 MB ? eta -:--:--\n",
      "   ------------------------ --------------- 1.3/2.1 MB 7.6 MB/s eta 0:00:01\n",
      "   ---------------------------------- ----- 1.8/2.1 MB 4.6 MB/s eta 0:00:01\n",
      "   ---------------------------------------- 2.1/2.1 MB 3.3 MB/s  0:00:00\n",
      "Using cached certifi-2026.11.20-py3-none-any.whl (127 kB)\n",
      "Downloading cffi-2.1.1-cp313-cp313-win_amd64.whl (185 kB)\n",
      "Downloading markdownify-1.2.4-py3-none-any.whl (15 kB)\n",
      "Installing collected packages: cffi, certifi, pandas, markdownify, curl_cffi, python-jobspy\n",
      "\n",
      "  Attempting uninstall: cffi\n",
      "\n",
      "    Found existing installation: cffi 2.0.0\n",
      "\n",
      "    Uninstalling cffi-2.0.0:\n",
      "\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "      Successfully uninstalled cffi-2.0.0\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "  Attempting uninstall: certifi\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "    Found existing installation: certifi 2025.11.12\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "    Uninstalling certifi-2025.11.12:\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "      Successfully uninstalled certifi-2025.11.12\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "  Attempting uninstall: pandas\n",
      "   ---------------------------------------- 0/6 [cffi]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "    Found existing installation: pandas 2.3.3\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "    Uninstalling pandas-2.3.3:\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "      Successfully uninstalled pandas-2.3.3\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   ------------- -------------------------- 2/6 [pandas]\n",
      "   -------------------- ------------------- 3/6 [markdownify]\n",
      "   -------------------------- ------------- 4/6 [curl_cffi]\n",
      "   -------------------------- ------------- 4/6 [curl_cffi]\n",
      "   --------------------------------- ------ 5/6 [python-jobspy]\n",
      "   ---------------------------------------- 6/6 [python-jobspy]\n",
      "\n",
      "Successfully installed certifi-2026.11.20 cffi-2.1.1 curl_cffi-0.17.0 markdownify-1.2.4 pandas-3.1.2 python-jobspy-1.5.0\n",
      "Note: you may need to restart the kernel to use updated packages.\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "  WARNING: Failed to remove contents in a temporary directory 'C:\\Users\\sange\\AppData\\Local\\Temp\\pip-uninstall-b1npr8db'.\n",
      "  You can safely remove it manually.\n",
      "ERROR: pip's dependency resolver does not currently take into account all the packages that are installed. This behaviour is the source of the following dependency conflicts.\n",
      "streamlit 1.51.0 requires pandas<3,>=1.4.0, but you have pandas 3.1.2 which is incompatible.\n",
      "\n",
      "[notice] A new release of pip is available: 26.1.2 -> 26.3\n",
      "[notice] To update, run: python.exe -m pip install --upgrade pip\n"
     ]
    }
   ],
   "source": [
    "pip install -U python-jobspy pandas"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "2c3057bd-fe8c-44c6-8ac1-30702a248beb",
   "metadata": {},
   "outputs": [],
   "source": [
    "import time"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "ce7e2be4-bb18-46f7-9da7-022414c2a190",
   "metadata": {
    "collapsed": true,
    "jupyter": {
     "outputs_hidden": true
    }
   },
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\anaconda3\\Lib\\site-packages\\pandas\\core\\arrays\\masked.py:63: UserWarning: Pandas requires version '1.5.0' or newer of 'bottleneck' (version '1.4.2' currently installed).\n",
      "  from pandas.core import (\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 24,
   "id": "f1623358-6dd1-431e-8556-bf491cc33382",
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "b1d18a33-27a6-4e9d-8232-a38d9d0fea07",
   "metadata": {},
   "outputs": [],
   "source": [
    "from jobspy import scrape_jobs"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "e2819f24-9e84-4860-ab47-eb7d3553e578",
   "metadata": {},
   "outputs": [],
   "source": [
    "it_roles = [\n",
    "    \"Software Engineer\",\n",
    "    \"Full Stack Developer\",\n",
    "    \"Data Engineer\",\n",
    "    \"Data scientist\",\n",
    "    \"Data Analyst\",\n",
    "    \"DevOps Engineer\",\n",
    "    \"Cloud Engineer\",\n",
    "    \"QA Automation Engineer\",\n",
    "    \"Cybersecurity Analyst\",\n",
    "    \"Project Manager\",\n",
    "    \"project Management\",\n",
    "]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "471b7b66-85cd-4f16-8c3d-f91bb367fea9",
   "metadata": {},
   "outputs": [],
   "source": [
    "all_jobs=[]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "233454ad-7116-41d4-906b-673d40e506a0",
   "metadata": {
    "collapsed": true,
    "jupyter": {
     "outputs_hidden": true
    }
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: Software Engineer in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: Full Stack Developer in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: Data Engineer in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "WARNING:jobspy.linkedin:job 4494835471: response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.linkedin:job 4497198737: response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.linkedin:job 4466501068: response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.linkedin:job 4498122284: response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.linkedin:job 4497288911: response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.linkedin:job 4498117318: response status code 429 (blocked: use a proxy)\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: Data scientist in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: Data Analyst in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "WARNING:jobspy.linkedin:job 4498268451: response status code 429 (blocked: use a proxy)\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: DevOps Engineer in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: Cloud Engineer in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: QA Automation Engineer in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: Cybersecurity Analyst in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "WARNING:jobspy.linkedin:job 4498107611: response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.linkedin:job 4495469256: response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.linkedin:job 4498185079: response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.linkedin:job 4496720624: response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.linkedin:job 4472718239: response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.linkedin:job 4432291080: response status code 429 (blocked: use a proxy)\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: Project Manager in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scraping: project Management in Bengaluru...\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\2187492532.py:4: DeprecationWarning: linkedin_fetch_description is deprecated; use fetch_description\n",
      "  jobs = scrape_jobs(\n",
      "ERROR:jobspy.linkedin:response status code 429 (blocked: use a proxy)\n",
      "WARNING:jobspy.naukri:job 031226943495: Failed to perform, curl: (28) Operation timed out after 15004 milliseconds with 0 bytes received. See https://curl.se/libcurl/c/libcurl-errors.html first for more details.\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Saved 1293 unique IT jobs to bengaluru_it_jobs_raw.csv\n"
     ]
    }
   ],
   "source": [
    "for role in it_roles:\n",
    "    print(f\"Scraping: {role} in Bengaluru...\")\n",
    "    try:\n",
    "        jobs = scrape_jobs(\n",
    "            site_name=[\"naukri\", \"indeed\", \"linkedin\", \"glassdoor\"],\n",
    "            search_term=role,\n",
    "            location=\"Bengaluru, Karnataka\",\n",
    "            results_wanted=50,          \n",
    "            hours_old=72,               \n",
    "            country_indeed=\"India\",     \n",
    "            linkedin_fetch_description=True, \n",
    "        )\n",
    "        jobs[\"search_query\"] = role\n",
    "        all_jobs.append(jobs)\n",
    "    except Exception as e:\n",
    "        print(f\"Error scraping {role}: {e}\")\n",
    "    \n",
    "    \n",
    "    time.sleep(5)\n",
    "\n",
    "\n",
    "if all_jobs:\n",
    "    df = pd.concat(all_jobs, ignore_index=True)\n",
    "    df = df.drop_duplicates(subset=[\"job_url\"])\n",
    "    df.to_csv(\"bengaluru_it_jobs_raw.csv\", index=False)\n",
    "    print(f\"Saved {len(df)} unique IT jobs to bengaluru_it_jobs_raw.csv\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "5d67aacc-7bc3-4332-9ab0-2e026108d330",
   "metadata": {},
   "outputs": [],
   "source": [
    "df = pd.read_csv(\"bengaluru_it_jobs_raw.csv\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 10,
   "id": "e80330ce-876f-4d37-8ab1-6df73071dafb",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      " 1. DATASET SHAPE\n",
      "Rows: 1293 | Columns: 35\n",
      "\n"
     ]
    }
   ],
   "source": [
    "print(\" 1. DATASET SHAPE\")\n",
    "print(f\"Rows: {df.shape[0]} | Columns: {df.shape[1]}\\n\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 11,
   "id": "ab6224a0-25e3-496f-be8b-6a2495e8c076",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "2. JOBS BY PLATFORM\n",
      "site\n",
      "indeed       415\n",
      "glassdoor    406\n",
      "naukri       382\n",
      "linkedin      90\n",
      "Name: count, dtype: int64 \n",
      "\n"
     ]
    }
   ],
   "source": [
    "print(\"2. JOBS BY PLATFORM\")\n",
    "print(df[\"site\"].value_counts(dropna=False), \"\\n\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 46,
   "id": "ef4e82ec-59a9-4a5c-b179-d20aa3907836",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "search_query\n",
      "Project Manager           234\n",
      "Data Engineer             164\n",
      "Software Engineer         160\n",
      "Full Stack Developer      127\n",
      "Data Analyst              120\n",
      "QA Automation Engineer    116\n",
      "Data Scientist            110\n",
      "DevOps Engineer            99\n",
      "Cybersecurity Analyst      83\n",
      "Cloud Engineer             66\n",
      "Name: count, dtype: int64 \n",
      "\n"
     ]
    }
   ],
   "source": [
    "#print(\" 3. JOBS BY SEARCH QUERY \")\n",
    "if \"search_query\" in df.columns:\n",
    "    print(df[\"search_query\"].value_counts(), \"\\n\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 13,
   "id": "91dd14e9-4155-48c1-bb5a-6b092e7a7b39",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "4. MISSING DATA % (TOP 15 COLUMNS) \n",
      "job_level                94.0\n",
      "emails                   89.9\n",
      "vacancy_count            74.4\n",
      "job_url_direct           72.9\n",
      "skills                   70.6\n",
      "work_from_home_type      70.5\n",
      "job_function             70.5\n",
      "experience_range         70.5\n",
      "listing_type             68.6\n",
      "min_amount               58.6\n",
      "max_amount               58.5\n",
      "currency                 58.1\n",
      "interval                 58.1\n",
      "salary_source            58.1\n",
      "company_reviews_count    54.1\n",
      "dtype: float64 \n",
      "\n"
     ]
    }
   ],
   "source": [
    "print(\"4. MISSING DATA % (TOP 15 COLUMNS) \")\n",
    "missing_pct = (df.isna().mean() * 100).round(1).sort_values(ascending=False)\n",
    "print(missing_pct.head(15), \"\\n\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "3224cedd-8502-42b1-86bb-6cc2e9113d96",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "5. SALARY & DESCRIPTION HEALTH\n",
      "Rows with Job Description: 1279 (98.9%)\n",
      "Rows with Salary Data:     535 (41.4%)\n",
      "\n"
     ]
    }
   ],
   "source": [
    "print(\"5. SALARY & DESCRIPTION HEALTH\")\n",
    "has_desc = df[\"description\"].notna().sum() if \"description\" in df.columns else 0\n",
    "has_sal = df[\"min_amount\"].notna().sum() if \"min_amount\" in df.columns else 0\n",
    "print(f\"Rows with Job Description: {has_desc} ({has_desc/len(df)*100:.1f}%)\")\n",
    "print(f\"Rows with Salary Data:     {has_sal} ({has_sal/len(df)*100:.1f}%)\\n\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "id": "cc40a073-865b-48ec-ac17-7f26f151c7a1",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Sample Salary Values:\n",
      "                                               title interval  min_amount  \\\n",
      "0  Salesforce Technical Lead / Senior Salesforce ...   yearly   1200000.0   \n",
      "2                   Software Development Engineer II   yearly    187500.0   \n",
      "3                            Staff Software Engineer   yearly    195000.0   \n",
      "4                            Software Engineer (SRE)   yearly    118853.0   \n",
      "6                                Front End Developer   yearly    307000.0   \n",
      "\n",
      "   max_amount currency  \n",
      "0   2000000.0      INR  \n",
      "2    760000.0      INR  \n",
      "3    966000.0      INR  \n",
      "4   1000000.0      INR  \n",
      "6   2510000.0      INR  \n"
     ]
    }
   ],
   "source": [
    "if has_sal > 0:\n",
    "    print(\"Sample Salary Values:\")\n",
    "    print(df[[\"title\", \"interval\", \"min_amount\", \"max_amount\", \"currency\"]].dropna(subset=[\"min_amount\"]).head(5))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 16,
   "id": "e7375d55-e836-4639-8145-6a84dccfc812",
   "metadata": {},
   "outputs": [],
   "source": [
    "import re"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 17,
   "id": "462c3636-9141-4ffb-9821-9695f03a0902",
   "metadata": {},
   "outputs": [],
   "source": [
    "query_map = {\n",
    "    \"project Management\": \"Project Manager\",\n",
    "    \"Data scientist\": \"Data Scientist\",\n",
    "}"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 18,
   "id": "6690e228-c2de-4f61-8684-af46cef8631e",
   "metadata": {},
   "outputs": [],
   "source": [
    "df[\"search_query\"] = df[\"search_query\"].replace(query_map)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "b11b1e36-7996-4cd4-9fac-c4383789eb1d",
   "metadata": {},
   "outputs": [],
   "source": [
    "df = df.dropna(subset=[\"description\"]).copy()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "d5baa0d2-6b2c-438a-8210-fe437e06eea7",
   "metadata": {},
   "outputs": [],
   "source": [
    "df[\"text_combined\"] = (df[\"title\"].fillna(\"\") + \" \" + df[\"description\"].fillna(\"\")).str.lower()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 25,
   "id": "9063bb1f-4e2e-4453-afc3-4526de23352b",
   "metadata": {},
   "outputs": [],
   "source": [
    "def normalize_to_lpa(row):\n",
    "    if pd.isna(row[\"min_amount\"]) or row[\"currency\"] != \"INR\":\n",
    "        return np.nan\n",
    "    mid = np.nanmean([row[\"min_amount\"], row[\"max_amount\"]])\n",
    "    interval = str(row[\"interval\"]).lower()\n",
    "    \n",
    "    if interval == \"monthly\":\n",
    "        annual = mid * 12\n",
    "    elif interval == \"hourly\":\n",
    "        annual = mid * 2080\n",
    "    else:\n",
    "        annual = mid  # yearly\n",
    "    return round(annual / 100000, 2)  \n",
    "df[\"salary_lpa\"] = df.apply(normalize_to_lpa, axis=1)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 26,
   "id": "d27e595d-afcd-4b46-8482-a8dda5265cca",
   "metadata": {},
   "outputs": [],
   "source": [
    "valid_sal = df[\"salary_lpa\"].dropna()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 27,
   "id": "86e03186-a5c5-4e2b-942b-bc86485d0592",
   "metadata": {},
   "outputs": [],
   "source": [
    "q1, q3 = np.percentile(valid_sal, [25, 75])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 28,
   "id": "d72c13f8-6ceb-402d-a47b-29fbf7983ca6",
   "metadata": {},
   "outputs": [],
   "source": [
    "iqr = q3-q1"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 29,
   "id": "ac519ba3-4c73-45cc-bdc8-169500aae6f5",
   "metadata": {},
   "outputs": [],
   "source": [
    "lower_bound = max(2.0, q1 - 1.5 * iqr)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 30,
   "id": "b759a9d0-329e-4c44-b934-6e30963f5d5c",
   "metadata": {},
   "outputs": [],
   "source": [
    "upper_bound = q3 + 1.5 * iqr"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 31,
   "id": "aaf52213-5cf9-414e-9619-8905e585358a",
   "metadata": {},
   "outputs": [],
   "source": [
    "def extract_seniority(title):\n",
    "    t = str(title).lower()\n",
    "    if re.search(r\"\\b(intern|fresher|trainee|graduate|junior|jr\\.?|entry)\\b\", t):\n",
    "        return \"Junior\"\n",
    "    elif re.search(r\"\\b(principal|staff|architect|director|vp|head)\\b\", t):\n",
    "        return \"Staff/Architect\"\n",
    "    elif re.search(r\"\\b(manager|lead|tech lead|team lead)\\b\", t):\n",
    "        return \"Lead/Manager\"\n",
    "    elif re.search(r\"\\b(senior|sr\\.?|iii|3|iv|4)\\b\", t):\n",
    "        return \"Senior\"\n",
    "    return \"Mid-Level\"\n",
    "\n",
    "df[\"seniority\"] = df[\"title\"].apply(extract_seniority)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 32,
   "id": "5795f5cc-b6cd-4868-9b0c-433d0e52a177",
   "metadata": {},
   "outputs": [],
   "source": [
    "def extract_work_mode(text):\n",
    "    if re.search(r\"\\b(remote|work from home|wfh)\\b\", text):\n",
    "        return \"Remote\"\n",
    "    elif re.search(r\"\\b(hybrid)\\b\", text):\n",
    "        return \"Hybrid\"\n",
    "    return \"On-site\"\n",
    "\n",
    "df[\"work_mode\"] = df[\"text_combined\"].apply(extract_work_mode)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 34,
   "id": "a9b84f4e-7c7c-4ee1-8363-70d673bfc44b",
   "metadata": {},
   "outputs": [],
   "source": [
    "SKILL_PATTERNS = {\n",
    "    \"Python\": r\"\\bpython\\b\",\n",
    "    \"SQL\": r\"\\bsql\\b\",\n",
    "    \"Java\": r\"\\bjava\\b(?!script)\",\n",
    "    \"JavaScript\": r\"\\b(javascript|js)\\b\",\n",
    "    \"TypeScript\": r\"\\btypescript\\b\",\n",
    "    \"React\": r\"\\breact(\\.js)?\\b\",\n",
    "    \"Node.js\": r\"\\bnode(\\.js)?\\b\",\n",
    "    \"AWS\": r\"\\b(aws|amazon web services)\\b\",\n",
    "    \"Azure\": r\"\\bazure\\b\",\n",
    "    \"GCP\": r\"\\b(gcp|google cloud)\\b\",\n",
    "    \"Docker\": r\"\\bdocker\\b\",\n",
    "    \"Kubernetes\": r\"\\b(kubernetes|k8s)\\b\",\n",
    "    \"Terraform\": r\"\\bterraform\\b\",\n",
    "    \"CI/CD\": r\"\\b(ci/cd|jenkins|github actions|gitlab ci)\\b\",\n",
    "    \"Spark\": r\"\\b(spark|pyspark)\\b\",\n",
    "    \"Kafka\": r\"\\bkafka\\b\",\n",
    "    \"Airflow\": r\"\\bairflow\\b\",\n",
    "    \"Snowflake\": r\"\\bsnowflake\\b\",\n",
    "    \"Databricks\": r\"\\bdatabricks\\b\",\n",
    "    \"Power BI\": r\"\\bpower\\s?bi\\b\",\n",
    "    \"Tableau\": r\"\\btableau\\b\",\n",
    "    \"Machine Learning\": r\"\\b(machine learning|ml)\\b\",\n",
    "    \"Deep Learning\": r\"\\b(deep learning|pytorch|tensorflow)\\b\",\n",
    "    \"NLP/LLM\": r\"\\b(nlp|llm|generative ai|genai|langchain)\\b\",\n",
    "    \"Pandas\": r\"\\bpandas\\b\",\n",
    "    \"Scikit-learn\": r\"\\b(scikit-learn|sklearn)\\b\",\n",
    "    \"Git\": r\"\\bgit\\b\",\n",
    "    \"Linux\": r\"\\blinux\\b\",\n",
    "    \"Selenium\": r\"\\bselenium\\b\",\n",
    "    \"Playwright\": r\"\\bplaywright\\b\",\n",
    "    \"REST API\": r\"\\b(rest|restful|api)\\b\",\n",
    "    \"Microservices\": r\"\\bmicroservices\\b\",\n",
    "    \"Agile/Scrum\": r\"\\b(agile|scrum|jira)\\b\",\n",
    "    \"Cybersecurity\": r\"\\b(siem|soc|owasp|penetration testing|cybersecurity)\\b\",\n",
    "}"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 35,
   "id": "01311c81-0614-481e-9822-793941e45747",
   "metadata": {
    "collapsed": true,
    "jupyter": {
     "outputs_hidden": true
    },
    "scrolled": true
   },
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n",
      "C:\\Users\\sange\\AppData\\Local\\Temp\\ipykernel_31500\\1068702382.py:2: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.\n",
      "  df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)\n"
     ]
    }
   ],
   "source": [
    "for skill, pattern in SKILL_PATTERNS.items():\n",
    "    df[f\"skill_{skill}\"] = df[\"text_combined\"].str.contains(pattern, regex=True).astype(int)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 36,
   "id": "886ed5a5-8f36-4d08-a243-6a98bf3eb32e",
   "metadata": {},
   "outputs": [],
   "source": [
    "df.drop(columns=[\"text_combined\"]).to_csv(\"bengaluru_it_jobs_cleaned.csv\", index=False)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 39,
   "id": "8e4a88f4-d4a9-4abe-a3be-afc5ffa7a184",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Cleaned rows saved: 1279\n"
     ]
    }
   ],
   "source": [
    "print(f\"Cleaned rows saved: {len(df)}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 42,
   "id": "a7f616f3-37a5-4ced-bf6a-904e95f6186f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Valid clean salaries (LPA): 535 | Median: 6.8 LPA\n"
     ]
    }
   ],
   "source": [
    "print(f\"Valid clean salaries (LPA): {df['salary_lpa'].notna().sum()} | Median: {df['salary_lpa'].median():.1f} LPA\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 43,
   "id": "a22fb1a1-c146-46e2-8c6b-ea4ef62ba6a5",
   "metadata": {
    "collapsed": true,
    "jupyter": {
     "outputs_hidden": true
    }
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "SENIORITY DISTRIBUTION\n",
      "seniority\n",
      "Mid-Level          698\n",
      "Senior             255\n",
      "Lead/Manager       229\n",
      "Staff/Architect     78\n",
      "Junior              19\n",
      "Name: count, dtype: int64\n",
      "\n",
      "TOP 10 IN-DEMAND SKILLS\n",
      "Python              460\n",
      "CI/CD               407\n",
      "SQL                 398\n",
      "AWS                 362\n",
      "Azure               361\n",
      "REST API            348\n",
      "Agile/Scrum         348\n",
      "Machine Learning    225\n",
      "Java                219\n",
      "Git                 218\n",
      "dtype: int64\n"
     ]
    }
   ],
   "source": [
    "print(\"\\nSENIORITY DISTRIBUTION\")\n",
    "print(df[\"seniority\"].value_counts())\n",
    "print(\"\\nTOP 10 IN-DEMAND SKILLS\")\n",
    "skill_totals = df[[f\"skill_{s}\" for s in SKILL_PATTERNS]].sum().sort_values(ascending=False)\n",
    "skill_totals.index = skill_totals.index.str.replace(\"skill_\", \"\")\n",
    "print(skill_totals.head(10))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 49,
   "id": "ae1276e7-6be3-4eee-a17d-df4649205b33",
   "metadata": {},
   "outputs": [],
   "source": [
    "from sklearn.feature_extraction.text import TfidfVectorizer\n",
    "from sklearn.cluster import KMeans"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 50,
   "id": "dd7a5d2f-f0bf-4ae6-8fe2-3d128a42286b",
   "metadata": {},
   "outputs": [],
   "source": [
    "tfidf = TfidfVectorizer(\n",
    "    max_features=1000,\n",
    "    stop_words=\"english\",\n",
    "    ngram_range=(1, 2),\n",
    "    min_df=5\n",
    ")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 51,
   "id": "f77c9ae2-ef53-434a-b7c5-ee71b1a04fdf",
   "metadata": {},
   "outputs": [],
   "source": [
    "X_text = tfidf.fit_transform(df[\"description\"].fillna(\"\"))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 52,
   "id": "42c9936d-7427-497f-b802-20e7871a5b85",
   "metadata": {},
   "outputs": [],
   "source": [
    "k = 6\n",
    "kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 53,
   "id": "83a3053a-6b7a-4c46-ba71-e1bfa027a50f",
   "metadata": {},
   "outputs": [],
   "source": [
    "df[\"role_cluster\"] = kmeans.fit_predict(X_text)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 54,
   "id": "f5507589-b236-425c-8a79-1b621d616adc",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "DISCOVERED ROLE CLUSTERS\n",
      "Cluster 0 (247 jobs): ai, experience, cloud, infrastructure, aws, azure, engineering, devops\n",
      "Cluster 1 (415 jobs): experience, security, business, work, management, support, skills, team\n",
      "Cluster 2 (102 jobs): test, testing, cisco, automation, experience, qa, ai, quality\n",
      "Cluster 3 (232 jobs): data, experience, analytics, business, sql, ai, databricks, engineering\n",
      "Cluster 4 (145 jobs): project, projects, management, site, 00, experience, 000 00, project management\n",
      "Cluster 5 (138 jobs): java, spring, experience, spring boot, boot, angular, microservices, developer\n"
     ]
    }
   ],
   "source": [
    "print(\"DISCOVERED ROLE CLUSTERS\")\n",
    "terms = tfidf.get_feature_names_out()\n",
    "order_centroids = kmeans.cluster_centers_.argsort()[:, ::-1]\n",
    "for i in range(k):\n",
    "    top_words = [terms[ind] for ind in order_centroids[i, :8]]\n",
    "    count = (df[\"role_cluster\"] == i).sum()\n",
    "    print(f\"Cluster {i} ({count} jobs): {', '.join(top_words)}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 62,
   "id": "58ef292d-2c7e-408b-aed0-5e3a957aad3d",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Skill columns found: 34\n",
      "Test MAE: 6.49 LPA\n",
      "Test R²:  -0.019\n"
     ]
    }
   ],
   "source": [
    "from sklearn.model_selection import train_test_split\n",
    "from sklearn.preprocessing import OneHotEncoder\n",
    "from sklearn.compose import ColumnTransformer\n",
    "from sklearn.pipeline import Pipeline\n",
    "from sklearn.ensemble import RandomForestRegressor\n",
    "from sklearn.metrics import mean_absolute_error, r2_score\n",
    "\n",
    "# 1. Collect skill columns and recreate skill_count if missing\n",
    "skill_cols = [c for c in df.columns if c.startswith(\"skill_\") and c != \"skill_count\"]\n",
    "print(f\"Skill columns found: {len(skill_cols)}\")\n",
    "\n",
    "if \"skill_count\" not in df.columns:\n",
    "    df[\"skill_count\"] = df[skill_cols].sum(axis=1)\n",
    "\n",
    "# 2. Pick the clean salary column (fallback to salary_lpa if needed)\n",
    "target_col = \"salary_lpa_clean\" if \"salary_lpa_clean\" in df.columns else \"salary_lpa\"\n",
    "sal_df = df.dropna(subset=[target_col]).copy()\n",
    "\n",
    "cat_cols = [\"seniority\", \"work_mode\", \"role_cluster\"]\n",
    "num_cols = [\"skill_count\"] + skill_cols\n",
    "\n",
    "X = sal_df[cat_cols + num_cols]\n",
    "y = sal_df[target_col]\n",
    "\n",
    "# 3. Train/test split & pipeline\n",
    "X_train, X_test, y_train, y_test = train_test_split(\n",
    "    X, y, test_size=0.2, random_state=42\n",
    ")\n",
    "\n",
    "preprocessor = ColumnTransformer(\n",
    "    transformers=[\n",
    "        (\"cat\", OneHotEncoder(handle_unknown=\"ignore\"), cat_cols),\n",
    "        (\"num\", \"passthrough\", num_cols),\n",
    "    ]\n",
    ")\n",
    "\n",
    "model = Pipeline(steps=[\n",
    "    (\"preprocessor\", preprocessor),\n",
    "    (\"regressor\", RandomForestRegressor(n_estimators=200, max_depth=10, random_state=42))\n",
    "])\n",
    "\n",
    "model.fit(X_train, y_train)\n",
    "y_pred = model.predict(X_test)\n",
    "\n",
    "print(f\"Test MAE: {mean_absolute_error(y_test, y_pred):.2f} LPA\")\n",
    "print(f\"Test R²:  {r2_score(y_test, y_pred):.3f}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 63,
   "id": "0a5f2438-7e60-4c46-95af-613955c0b8b8",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "=== TOP 10 SALARY DRIVERS ===\n",
      "skill_count                  0.1528\n",
      "role_cluster_4               0.1033\n",
      "skill_CI/CD                  0.0771\n",
      "skill_Microservices          0.0479\n",
      "seniority_Staff/Architect    0.0466\n",
      "skill_Snowflake              0.0452\n",
      "seniority_Lead/Manager       0.0385\n",
      "skill_AWS                    0.0286\n",
      "skill_Python                 0.0246\n",
      "role_cluster_3               0.0227\n",
      "dtype: float64\n",
      "\n",
      "Saved bengaluru_it_jobs_ml.csv successfully.\n"
     ]
    }
   ],
   "source": [
    "ohe_names = list(\n",
    "    model.named_steps[\"preprocessor\"]\n",
    "    .named_transformers_[\"cat\"]\n",
    "    .get_feature_names_out(cat_cols)\n",
    ")\n",
    "feature_names = ohe_names + num_cols\n",
    "importances = model.named_steps[\"regressor\"].feature_importances_\n",
    "\n",
    "feat_imp = pd.Series(importances, index=feature_names).sort_values(ascending=False)\n",
    "print(\"=== TOP 10 SALARY DRIVERS ===\")\n",
    "print(feat_imp.head(10).round(4))\n",
    "\n",
    "df[\"predicted_salary_lpa\"] = np.round(model.predict(df[cat_cols + num_cols]), 2)\n",
    "df.to_csv(\"bengaluru_it_jobs_ml.csv\", index=False)\n",
    "print(\"\\nSaved bengaluru_it_jobs_ml.csv successfully.\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 64,
   "id": "4c352947-421a-40bb-b63d-6ca63fa42822",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Threshold: > 6.8 LPA\n",
      "Test ROC-AUC: 0.606\n",
      "\n",
      "              precision    recall  f1-score   support\n",
      "\n",
      "Below Median       0.56      0.57      0.57        54\n",
      "Above Median       0.56      0.55      0.55        53\n",
      "\n",
      "    accuracy                           0.56       107\n",
      "   macro avg       0.56      0.56      0.56       107\n",
      "weighted avg       0.56      0.56      0.56       107\n",
      "\n"
     ]
    }
   ],
   "source": [
    "from sklearn.ensemble import RandomForestClassifier\n",
    "from sklearn.metrics import classification_report, roc_auc_score\n",
    "\n",
    "# Define target: 1 = High-Pay (above median LPA), 0 = Below median\n",
    "median_sal = sal_df[target_col].median()\n",
    "y_cls = (sal_df[target_col] > median_sal).astype(int)\n",
    "\n",
    "X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(\n",
    "    X, y_cls, test_size=0.2, random_state=42, stratify=y_cls\n",
    ")\n",
    "\n",
    "clf = Pipeline(steps=[\n",
    "    (\"preprocessor\", preprocessor),\n",
    "    (\"classifier\", RandomForestClassifier(\n",
    "        n_estimators=200, max_depth=6, min_samples_leaf=5, random_state=42\n",
    "    ))\n",
    "])\n",
    "\n",
    "clf.fit(X_train_c, y_train_c)\n",
    "y_pred_c = clf.predict(X_test_c)\n",
    "y_prob_c = clf.predict_proba(X_test_c)[:, 1]\n",
    "\n",
    "print(f\"Threshold: > {median_sal:.1f} LPA\")\n",
    "print(f\"Test ROC-AUC: {roc_auc_score(y_test_c, y_prob_c):.3f}\\n\")\n",
    "print(classification_report(y_test_c, y_pred_c, target_names=[\"Below Median\", \"Above Median\"]))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 65,
   "id": "216ae3ef-e081-4db3-838f-f13e2e065251",
   "metadata": {
    "collapsed": true,
    "jupyter": {
     "outputs_hidden": true
    },
    "scrolled": true
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: torch in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (2.13.0)\n",
      "Requirement already satisfied: sentence-transformers in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (5.6.0)\n",
      "Requirement already satisfied: filelock in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from torch) (3.20.0)\n",
      "Requirement already satisfied: typing-extensions>=4.10.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from torch) (4.15.0)\n",
      "Requirement already satisfied: setuptools>=77.0.3 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from torch) (80.9.0)\n",
      "Requirement already satisfied: sympy>=1.13.3 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from torch) (1.14.0)\n",
      "Requirement already satisfied: networkx>=2.5.1 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from torch) (3.5)\n",
      "Requirement already satisfied: jinja2 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from torch) (3.1.6)\n",
      "Requirement already satisfied: fsspec>=0.8.5 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from torch) (2025.10.0)\n",
      "Requirement already satisfied: transformers<6.0.0,>=4.41.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from sentence-transformers) (5.14.1)\n",
      "Requirement already satisfied: huggingface-hub>=0.23.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from sentence-transformers) (1.24.0)\n",
      "Requirement already satisfied: numpy>=1.20.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from sentence-transformers) (2.3.5)\n",
      "Requirement already satisfied: scikit-learn>=0.22.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from sentence-transformers) (1.7.2)\n",
      "Requirement already satisfied: scipy>=1.0.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from sentence-transformers) (1.16.3)\n",
      "Requirement already satisfied: tqdm>=4.0.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from sentence-transformers) (4.67.1)\n",
      "Requirement already satisfied: packaging>=20.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from transformers<6.0.0,>=4.41.0->sentence-transformers) (25.0)\n",
      "Requirement already satisfied: pyyaml>=5.1 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from transformers<6.0.0,>=4.41.0->sentence-transformers) (6.0.3)\n",
      "Requirement already satisfied: regex>=2025.10.22 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from transformers<6.0.0,>=4.41.0->sentence-transformers) (2026.7.19)\n",
      "Requirement already satisfied: tokenizers<=0.23.0,>=0.22.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from transformers<6.0.0,>=4.41.0->sentence-transformers) (0.22.2)\n",
      "Requirement already satisfied: typer in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from transformers<6.0.0,>=4.41.0->sentence-transformers) (0.20.0)\n",
      "Requirement already satisfied: safetensors>=0.8.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from transformers<6.0.0,>=4.41.0->sentence-transformers) (0.8.0)\n",
      "Requirement already satisfied: click<9.0.0,>=8.4.2 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from huggingface-hub>=0.23.0->sentence-transformers) (8.4.2)\n",
      "Requirement already satisfied: hf-xet<2.0.0,>=1.5.1 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from huggingface-hub>=0.23.0->sentence-transformers) (1.5.2)\n",
      "Requirement already satisfied: httpx<1,>=0.23.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from huggingface-hub>=0.23.0->sentence-transformers) (0.28.1)\n",
      "Requirement already satisfied: colorama in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from click<9.0.0,>=8.4.2->huggingface-hub>=0.23.0->sentence-transformers) (0.4.6)\n",
      "Requirement already satisfied: anyio in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from httpx<1,>=0.23.0->huggingface-hub>=0.23.0->sentence-transformers) (4.10.0)\n",
      "Requirement already satisfied: certifi in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from httpx<1,>=0.23.0->huggingface-hub>=0.23.0->sentence-transformers) (2026.11.20)\n",
      "Requirement already satisfied: httpcore==1.* in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from httpx<1,>=0.23.0->huggingface-hub>=0.23.0->sentence-transformers) (1.0.9)\n",
      "Requirement already satisfied: idna in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from httpx<1,>=0.23.0->huggingface-hub>=0.23.0->sentence-transformers) (3.11)\n",
      "Requirement already satisfied: h11>=0.16 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from httpcore==1.*->httpx<1,>=0.23.0->huggingface-hub>=0.23.0->sentence-transformers) (0.16.0)\n",
      "Requirement already satisfied: joblib>=1.2.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from scikit-learn>=0.22.0->sentence-transformers) (1.5.2)\n",
      "Requirement already satisfied: threadpoolctl>=3.1.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from scikit-learn>=0.22.0->sentence-transformers) (3.5.0)\n",
      "Requirement already satisfied: mpmath<1.4,>=1.1.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from sympy>=1.13.3->torch) (1.3.0)\n",
      "Requirement already satisfied: sniffio>=1.1 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from anyio->httpx<1,>=0.23.0->huggingface-hub>=0.23.0->sentence-transformers) (1.3.0)\n",
      "Requirement already satisfied: MarkupSafe>=2.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from jinja2->torch) (3.0.2)\n",
      "Requirement already satisfied: shellingham>=1.3.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from typer->transformers<6.0.0,>=4.41.0->sentence-transformers) (1.5.4)\n",
      "Requirement already satisfied: rich>=10.11.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from typer->transformers<6.0.0,>=4.41.0->sentence-transformers) (14.2.0)\n",
      "Requirement already satisfied: markdown-it-py>=2.2.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from rich>=10.11.0->typer->transformers<6.0.0,>=4.41.0->sentence-transformers) (2.2.0)\n",
      "Requirement already satisfied: pygments<3.0.0,>=2.13.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from rich>=10.11.0->typer->transformers<6.0.0,>=4.41.0->sentence-transformers) (2.19.2)\n",
      "Requirement already satisfied: mdurl~=0.1 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from markdown-it-py>=2.2.0->rich>=10.11.0->typer->transformers<6.0.0,>=4.41.0->sentence-transformers) (0.1.2)\n",
      "Note: you may need to restart the kernel to use updated packages.\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "\n",
      "[notice] A new release of pip is available: 26.1.2 -> 26.3\n",
      "[notice] To update, run: python.exe -m pip install --upgrade pip\n"
     ]
    }
   ],
   "source": [
    "pip install torch sentence-transformers"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 66,
   "id": "43561876-a60c-4a67-8455-da89402078ac",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Running PyTorch on: cpu\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.\n"
     ]
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "c4eca4ae6b154ba5ab51e6a29b7a72d9",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "modules.json:   0%|          | 0.00/349 [00:00<?, ?B/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "C:\\Users\\sange\\anaconda3\\Lib\\site-packages\\huggingface_hub\\file_download.py:139: UserWarning: `huggingface_hub` cache-system uses symlinks by default to efficiently store duplicated files but your machine does not support them in C:\\Users\\sange\\.cache\\huggingface\\hub\\models--sentence-transformers--all-MiniLM-L6-v2. Caching files will still work but in a degraded version that might require more space on your disk. This warning can be disabled by setting the `HF_HUB_DISABLE_SYMLINKS_WARNING` environment variable. For more details, see https://huggingface.co/docs/huggingface_hub/how-to-cache#limitations.\n",
      "To support symlinks on Windows, you either need to activate Developer Mode or to run Python as an administrator. In order to activate developer mode, see this article: https://docs.microsoft.com/en-us/windows/apps/get-started/enable-your-device-for-development\n",
      "  warnings.warn(message)\n"
     ]
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "0ba89646f3e24052bdff09f35f9282c4",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "config_sentence_transformers.json:   0%|          | 0.00/116 [00:00<?, ?B/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "8e0aeb696fd14820a72da41b4ccf44fa",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "README.md:   0%|          | 0.00/10.5k [00:00<?, ?B/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "10cd6a8f8655404994098e973a788305",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "sentence_bert_config.json:   0%|          | 0.00/53.0 [00:00<?, ?B/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "32f785463a9f471c88703a02ed6f1ffd",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "config.json:   0%|          | 0.00/612 [00:00<?, ?B/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "0da1dd9700bb4558b7ba2931d004923d",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "model.safetensors: reconstructing file:   0%|          |  0.00B / 90.9MB            "
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "64340a929fd646a885fdb55ae32f35a4",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "model.safetensors: downloading bytes:           |  0.00B            "
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "63869c8790e441ff93d261fe39d79417",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "Loading weights:   0%|          | 0/103 [00:00<?, ?it/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "cc3c4cabcfe1490cb03c57fb9f3846ed",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "tokenizer_config.json:   0%|          | 0.00/350 [00:00<?, ?B/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "4f6545393aa544cca88ed120863e5d6c",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "vocab.txt:   0%|          | 0.00/232k [00:00<?, ?B/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "79c9006dd91547e79960aa5990f3f7f0",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "tokenizer.json:   0%|          | 0.00/466k [00:00<?, ?B/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "40a01e1ffe7c41f6bfe54b59bf7357d0",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "special_tokens_map.json:   0%|          | 0.00/112 [00:00<?, ?B/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "16570f5a9fff474aa51c619e55963cfc",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "config.json:   0%|          | 0.00/190 [00:00<?, ?B/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.jupyter.widget-view+json": {
       "model_id": "877462b7c5dc4939b0b21aaa68dff889",
       "version_major": 2,
       "version_minor": 0
      },
      "text/plain": [
       "Batches:   0%|          | 0/20 [00:00<?, ?it/s]"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Embeddings Tensor Shape: torch.Size([1279, 384])\n"
     ]
    }
   ],
   "source": [
    "import torch\n",
    "import torch.nn.functional as F\n",
    "import pandas as pd\n",
    "from sentence_transformers import SentenceTransformer\n",
    "\n",
    "# Use GPU if available, otherwise CPU\n",
    "device = \"cuda\" if torch.cuda.is_available() else \"cpu\"\n",
    "print(f\"Running PyTorch on: {device}\")\n",
    "\n",
    "df = pd.read_csv(\"bengaluru_it_jobs_ml.csv\")\n",
    "\n",
    "# Combine title + first 1,000 chars of description for rich, fast semantic encoding\n",
    "texts = (\n",
    "    df[\"title\"].fillna(\"\") + \" | \" + df[\"description\"].fillna(\"\").str[:1000]\n",
    ").tolist()\n",
    "\n",
    "model = SentenceTransformer(\"all-MiniLM-L6-v2\", device=device)\n",
    "embeddings = model.encode(\n",
    "    texts,\n",
    "    batch_size=64,\n",
    "    show_progress_bar=True,\n",
    "    convert_to_tensor=True\n",
    ")\n",
    "\n",
    "print(f\"Embeddings Tensor Shape: {embeddings.shape}\")  # Expected: [1279, 384]\n",
    "\n",
    "# Save tensor for reuse so you don't have to re-encode later\n",
    "torch.save(embeddings.cpu(), \"job_embeddings.pt\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 67,
   "id": "cceea0f6-a1fa-4fd8-bd47-4860316408ba",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "=== PYTORCH SEMANTIC ROLE SIMILARITY MATRIX ===\n",
      "                        Cloud Engineer  Cybersecurity Analyst  Data Analyst  \\\n",
      "Cloud Engineer                   1.000                  0.796         0.744   \n",
      "Cybersecurity Analyst            0.796                  1.000         0.870   \n",
      "Data Analyst                     0.744                  0.870         1.000   \n",
      "Data Engineer                    0.882                  0.797         0.836   \n",
      "Data Scientist                   0.821                  0.826         0.858   \n",
      "DevOps Engineer                  0.933                  0.710         0.657   \n",
      "Full Stack Developer             0.899                  0.761         0.740   \n",
      "Project Manager                  0.764                  0.785         0.827   \n",
      "QA Automation Engineer           0.875                  0.754         0.716   \n",
      "Software Engineer                0.883                  0.760         0.720   \n",
      "\n",
      "                        Data Engineer  Data Scientist  DevOps Engineer  \\\n",
      "Cloud Engineer                  0.882           0.821            0.933   \n",
      "Cybersecurity Analyst           0.797           0.826            0.710   \n",
      "Data Analyst                    0.836           0.858            0.657   \n",
      "Data Engineer                   1.000           0.900            0.834   \n",
      "Data Scientist                  0.900           1.000            0.747   \n",
      "DevOps Engineer                 0.834           0.747            1.000   \n",
      "Full Stack Developer            0.846           0.813            0.861   \n",
      "Project Manager                 0.776           0.778            0.738   \n",
      "QA Automation Engineer          0.856           0.817            0.866   \n",
      "Software Engineer               0.847           0.804            0.855   \n",
      "\n",
      "                        Full Stack Developer  Project Manager  \\\n",
      "Cloud Engineer                         0.899            0.764   \n",
      "Cybersecurity Analyst                  0.761            0.785   \n",
      "Data Analyst                           0.740            0.827   \n",
      "Data Engineer                          0.846            0.776   \n",
      "Data Scientist                         0.813            0.778   \n",
      "DevOps Engineer                        0.861            0.738   \n",
      "Full Stack Developer                   1.000            0.808   \n",
      "Project Manager                        0.808            1.000   \n",
      "QA Automation Engineer                 0.865            0.785   \n",
      "Software Engineer                      0.955            0.814   \n",
      "\n",
      "                        QA Automation Engineer  Software Engineer  \n",
      "Cloud Engineer                           0.875              0.883  \n",
      "Cybersecurity Analyst                    0.754              0.760  \n",
      "Data Analyst                             0.716              0.720  \n",
      "Data Engineer                            0.856              0.847  \n",
      "Data Scientist                           0.817              0.804  \n",
      "DevOps Engineer                          0.866              0.855  \n",
      "Full Stack Developer                     0.865              0.955  \n",
      "Project Manager                          0.785              0.814  \n",
      "QA Automation Engineer                   1.000              0.893  \n",
      "Software Engineer                        0.893              1.000  \n"
     ]
    }
   ],
   "source": [
    "roles = sorted(df[\"search_query\"].dropna().unique())\n",
    "role_centroids = []\n",
    "\n",
    "for role in roles:\n",
    "    idx = df.index[df[\"search_query\"] == role].tolist()\n",
    "    # Mean-pool PyTorch tensors for all jobs in this role\n",
    "    centroid = embeddings[idx].mean(dim=0)\n",
    "    role_centroids.append(centroid)\n",
    "\n",
    "# Stack into [num_roles, 384] tensor and L2-normalize\n",
    "centroid_matrix = torch.stack(role_centroids)\n",
    "centroid_norm = F.normalize(centroid_matrix, p=2, dim=1)\n",
    "\n",
    "# Pairwise cosine similarity matrix via PyTorch matmul\n",
    "sim_matrix = torch.matmul(centroid_norm, centroid_norm.T).cpu().numpy()\n",
    "\n",
    "sim_df = pd.DataFrame(sim_matrix, index=roles, columns=roles).round(3)\n",
    "print(\"=== PYTORCH SEMANTIC ROLE SIMILARITY MATRIX ===\")\n",
    "print(sim_df)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 68,
   "id": "f85ff6d8-4f46-46c0-9a33-2abd675837a6",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "=== SAMPLE CAREER PATHWAYS FOR DATA ANALYST ===\n",
      "          target_role  semantic_similarity                                                                           top_gap_skills\n",
      "Cybersecurity Analyst                0.870                  Cybersecurity (+66%), AWS (+18%), Azure (+11%), Linux (+11%), GCP (+8%)\n",
      "       Data Scientist                0.858 Machine Learning (+72%), Python (+55%), NLP/LLM (+52%), Deep Learning (+34%), AWS (+33%)\n",
      "        Data Engineer                0.836               Python (+40%), Spark (+39%), Azure (+37%), Databricks (+37%), CI/CD (+35%)\n",
      "      Project Manager                0.827                                                                        Minimal skill gap\n",
      "\n",
      "Saved bengaluru_career_pathways.csv successfully.\n"
     ]
    }
   ],
   "source": [
    "skill_cols = [c for c in df.columns if c.startswith(\"skill_\") and c != \"skill_count\"]\n",
    "sal_col = \"salary_lpa_clean\" if \"salary_lpa_clean\" in df.columns else \"salary_lpa\"\n",
    "\n",
    "pathways = []\n",
    "\n",
    "for current_role in roles:\n",
    "    curr_df = df[df[\"search_query\"] == current_role]\n",
    "    curr_skills = curr_df[skill_cols].mean()  # % of jobs requiring each skill\n",
    "    curr_sal = curr_df[sal_col].median()\n",
    "\n",
    "    for target_role in roles:\n",
    "        if current_role == target_role:\n",
    "            continue\n",
    "        \n",
    "        targ_df = df[df[\"search_query\"] == target_role]\n",
    "        targ_skills = targ_df[skill_cols].mean()\n",
    "        targ_sal = targ_df[sal_col].median()\n",
    "\n",
    "        # Find skills with the biggest positive demand jump\n",
    "        skill_gap = (targ_skills - curr_skills).sort_values(ascending=False)\n",
    "        top_gaps = [\n",
    "            f\"{s.replace('skill_', '')} (+{v*100:.0f}%)\"\n",
    "            for s, v in skill_gap.head(5).items() if v > 0.05\n",
    "        ]\n",
    "\n",
    "        pathways.append({\n",
    "            \"current_role\": current_role,\n",
    "            \"target_role\": target_role,\n",
    "            \"semantic_similarity\": sim_df.loc[current_role, target_role],\n",
    "            \"current_median_lpa\": round(curr_sal, 2) if pd.notna(curr_sal) else None,\n",
    "            \"target_median_lpa\": round(targ_sal, 2) if pd.notna(targ_sal) else None,\n",
    "            \"top_gap_skills\": \", \".join(top_gaps) if top_gaps else \"Minimal skill gap\"\n",
    "        })\n",
    "\n",
    "pathways_df = pd.DataFrame(pathways).sort_values(\n",
    "    by=[\"current_role\", \"semantic_similarity\"], ascending=[True, False]\n",
    ")\n",
    "pathways_df.to_csv(\"bengaluru_career_pathways.csv\", index=False)\n",
    "\n",
    "print(\"=== SAMPLE CAREER PATHWAYS FOR DATA ANALYST ===\")\n",
    "print(\n",
    "    pathways_df[pathways_df[\"current_role\"] == \"Data Analyst\"]\n",
    "    .head(4)[[\"target_role\", \"semantic_similarity\", \"top_gap_skills\"]]\n",
    "    .to_string(index=False)\n",
    ")\n",
    "print(\"\\nSaved bengaluru_career_pathways.csv successfully.\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 70,
   "id": "10edde60-6ea1-41fd-ba24-18d8de5574f2",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: sqlalchemy in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (2.0.43)\n",
      "Collecting pymysql\n",
      "  Downloading pymysql-1.2.4-py3-none-any.whl.metadata (4.2 kB)\n",
      "Requirement already satisfied: greenlet>=1 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from sqlalchemy) (3.2.4)\n",
      "Requirement already satisfied: typing-extensions>=4.6.0 in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (from sqlalchemy) (4.15.0)\n",
      "Downloading pymysql-1.2.4-py3-none-any.whl (46 kB)\n",
      "Installing collected packages: pymysql\n",
      "Successfully installed pymysql-1.2.4\n",
      "Note: you may need to restart the kernel to use updated packages.\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "\n",
      "[notice] A new release of pip is available: 26.1.2 -> 26.3\n",
      "[notice] To update, run: python.exe -m pip install --upgrade pip\n"
     ]
    }
   ],
   "source": [
    "pip install sqlalchemy pymysql"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 71,
   "id": "4a772f68-b843-4240-b6de-be75a696dd1b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Connected to MySQL: bengaluru_jobs_db\n",
      "All 5 tables loaded into MySQL successfully!\n"
     ]
    }
   ],
   "source": [
    "import os\n",
    "from urllib.parse import quote_plus\n",
    "from dotenv import load_dotenv\n",
    "import pandas as pd\n",
    "from sqlalchemy import create_engine, text\n",
    "\n",
    "load_dotenv()  # Reads your local .env file\n",
    "\n",
    "db_pass = os.getenv(\"MYSQL_PASSWORD\")\n",
    "engine = None\n",
    "\n",
    "if db_pass:\n",
    "    db_user = os.getenv(\"MYSQL_USER\", \"root\")\n",
    "    db_host = os.getenv(\"MYSQL_HOST\", \"127.0.0.1\")\n",
    "    db_port = os.getenv(\"MYSQL_PORT\", \"3306\")\n",
    "    db_name = os.getenv(\"MYSQL_DB\", \"bengaluru_jobs_db\")\n",
    "\n",
    "    engine = create_engine(\n",
    "        f\"mysql+pymysql://{db_user}:{quote_plus(db_pass)}@{db_host}:{db_port}/{db_name}?charset=utf8mb4\"\n",
    "    )\n",
    "\n",
    "    # Quick connection test\n",
    "    with engine.connect() as conn:\n",
    "        print(\"Connected to MySQL:\", conn.execute(text(\"SELECT DATABASE()\")).fetchone()[0])\n",
    "\n",
    "    # Load your CSVs\n",
    "    jobs_df = pd.read_csv(\"bengaluru_it_jobs_ml.csv\")\n",
    "    pathways_df = pd.read_csv(\"bengaluru_career_pathways.csv\")\n",
    "\n",
    "    # 1. Dimension Tables\n",
    "    dim_companies = (\n",
    "        jobs_df[[\"company\"]]\n",
    "        .dropna()\n",
    "        .drop_duplicates()\n",
    "        .rename(columns={\"company\": \"company_name\"})\n",
    "        .reset_index(drop=True)\n",
    "    )\n",
    "    dim_companies[\"company_id\"] = dim_companies.index + 1\n",
    "    dim_companies = dim_companies[[\"company_id\", \"company_name\"]]\n",
    "\n",
    "    skill_cols = [c for c in jobs_df.columns if c.startswith(\"skill_\") and c != \"skill_count\"]\n",
    "    dim_skills = pd.DataFrame({\n",
    "        \"skill_id\": range(1, len(skill_cols) + 1),\n",
    "        \"skill_name\": [c.replace(\"skill_\", \"\") for c in skill_cols]\n",
    "    })\n",
    "\n",
    "    # 2. Fact Table\n",
    "    jobs_df = jobs_df.reset_index(drop=True)\n",
    "    jobs_df[\"posting_id\"] = jobs_df.index + 1\n",
    "    jobs_df = jobs_df.merge(dim_companies, left_on=\"company\", right_on=\"company_name\", how=\"left\")\n",
    "\n",
    "    sal_col = \"salary_lpa_clean\" if \"salary_lpa_clean\" in jobs_df.columns else \"salary_lpa\"\n",
    "\n",
    "    fact_job_postings = jobs_df[[\n",
    "        \"posting_id\", \"company_id\", \"site\", \"search_query\", \"title\",\n",
    "        \"seniority\", \"work_mode\", \"role_cluster\", \"skill_count\",\n",
    "        sal_col, \"predicted_salary_lpa\", \"date_posted\", \"job_url\"\n",
    "    ]].rename(columns={sal_col: \"actual_salary_lpa\"})\n",
    "\n",
    "    # 3. Bridge Table (Many-to-Many: Jobs <-> Skills)\n",
    "    skill_name_to_id = dict(zip(dim_skills[\"skill_name\"], dim_skills[\"skill_id\"]))\n",
    "    bridge_rows = []\n",
    "\n",
    "    for _, row in jobs_df.iterrows():\n",
    "        pid = row[\"posting_id\"]\n",
    "        for col in skill_cols:\n",
    "            if row[col] == 1:\n",
    "                bridge_rows.append({\"posting_id\": pid, \"skill_id\": skill_name_to_id[col.replace(\"skill_\", \"\")]})\n",
    "\n",
    "    bridge_job_skills = pd.DataFrame(bridge_rows)\n",
    "\n",
    "    # 4. Push all 5 tables to MySQL\n",
    "    dim_companies.to_sql(\"dim_companies\", engine, if_exists=\"replace\", index=False)\n",
    "    dim_skills.to_sql(\"dim_skills\", engine, if_exists=\"replace\", index=False)\n",
    "    fact_job_postings.to_sql(\"fact_job_postings\", engine, if_exists=\"replace\", index=False)\n",
    "    bridge_job_skills.to_sql(\"bridge_job_skills\", engine, if_exists=\"replace\", index=False)\n",
    "    pathways_df.to_sql(\"agg_career_pathways\", engine, if_exists=\"replace\", index=False)\n",
    "\n",
    "    print(\"Pushed updated tables to local MySQL.\")\n",
    "else:\n",
    "    print(\"No local MYSQL_PASSWORD found; skipping MySQL push (CSV export only).\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 72,
   "id": "470a82cf-a6b9-4939-bd52-24dca13a3733",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "MySQL Views created successfully!\n"
     ]
    }
   ],
   "source": [
    "if engine is None:\n",
    "    print(\"Skipping MySQL views (no engine / CSV export only).\")\n",
    "else:\n",
    "    view_1 = \"\"\"\n",
    "    CREATE OR REPLACE VIEW vw_skill_intelligence AS\n",
    "    SELECT \n",
    "        s.skill_name,\n",
    "        COUNT(b.posting_id) AS job_count,\n",
    "        ROUND(AVG(f.actual_salary_lpa), 2) AS avg_actual_lpa,\n",
    "        ROUND(AVG(f.predicted_salary_lpa), 2) AS avg_predicted_lpa\n",
    "    FROM bridge_job_skills b\n",
    "    JOIN dim_skills s ON b.skill_id = s.skill_id\n",
    "    JOIN fact_job_postings f ON b.posting_id = f.posting_id\n",
    "    GROUP BY s.skill_name\n",
    "    ORDER BY job_count DESC;\n",
    "    \"\"\"\n",
    "\n",
    "    view_2 = \"\"\"\n",
    "    CREATE OR REPLACE VIEW vw_role_seniority_summary AS\n",
    "    SELECT \n",
    "        search_query AS role,\n",
    "        seniority,\n",
    "        work_mode,\n",
    "        COUNT(*) AS total_jobs,\n",
    "        ROUND(AVG(skill_count), 1) AS avg_skills_required,\n",
    "        ROUND(AVG(actual_salary_lpa), 2) AS avg_actual_lpa\n",
    "    FROM fact_job_postings\n",
    "    GROUP BY search_query, seniority, work_mode;\n",
    "    \"\"\"\n",
    "\n",
    "    with engine.begin() as conn:\n",
    "        conn.execute(text(view_1))\n",
    "        conn.execute(text(view_2))\n",
    "\n",
    "    print(\"MySQL Views created successfully!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "0a7aa165-be44-47a1-90e2-835d8a6ff974",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: python-dotenv in C:\\Users\\sange\\anaconda3\\Lib\\site-packages (1.1.0)\n",
      "Note: you may need to restart the kernel to use updated packages.\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "\n",
      "[notice] A new release of pip is available: 26.1.2 -> 26.3\n",
      "[notice] To update, run: python.exe -m pip install --upgrade pip\n"
     ]
    }
   ],
   "source": [
    "pip install python-dotenv"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "fdb29312-5f4a-4887-b2e8-e7da20fb4bef",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
