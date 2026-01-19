**AI Recipe Generator**

**Overview**

A Flask-based AI Recipe Generator that creates step-by-step recipes from user-provided ingredients using BoltIoT AI. The application is deployed on Render and runs on-demand, automatically sleeping when idle.

**Features**

AI-generated recipes based on available ingredients

Step-by-step cooking instructions with creative names

Simple web interface built with Flask and Bootstrap

Secure API key handling using environment variables

Deployed on Render Free Tier with sleep-on-idle support

**Tech Stack**

Python, Flask

BoltIoT AI

HTML, Bootstrap, JavaScript

Render (Deployment)

**Project Structure**
app.py
requirements.txt
Procfile

**Setup**

**Install dependencies:**

pip install -r requirements.txt


**Set environment variable:**

export BOLTAI_API_KEY=your_api_key

