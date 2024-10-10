# Notion PDF Automation
#### Video Demo: [Notion PDF Automation](https://youtu.be/AYmgxta8uK8)
#### Description:

## Overview:
In the first two semesters of my computer science degree, I manually copied the headings after each lecture and took screenshots of the slides to paste them into Notion. I didn't want to have a complete PDF in Notion so that I could insert notes in the middle. So I wanted to automate this, or at least automate it as much as possible.

For the final projekt of CS50 I have written a web application in Python with Flask that extracts and saves the slides as images for lecture slides. It also extracts the headings and uses the Notion API to create a Notion page and insert the headings on the page. The application runs in a Docker container on my Raspberry Pi.

## Files:
### app.py
The packages and libraries are imported at the beginning of the `app.py` file. My local time zone is also defined in the first lines. In addition, the database id's for the Notion databases are defined for the individual modules. In addition, the paths for the output folder and the log files are written in variables. After that the functions are written which will be explained in the following.

Let's start with the routes. If the page is called with get then the `index.html` file is rendered. The input field appears here, which is explained in the corresponding section of the `index.html` file. When the form is sent via POST, the actual PDF processing procedure begins. First, the form data and files submitted by the user are retrieved, in particular the selected module and the uploaded PDF file. A check is carried out to see whether a module has been selected and a file uploaded. If not, corresponding error messages are displayed.

If all the required data is available, the current date is saved in the format “day-month-year” and the time at which the process starts is recorded in order to calculate the runtime of the operation later. In addition, a log file is opened in the specified directory in which the course of the process is documented. The time when the automation was started is logged and the Notion secret is retrieved via the form in order to perform authentication with the Notion client.

Based on the selected module, the corresponding database ID is determined in the `check_which_module_selected` function and also written to the log file. The uploaded PDF file and the file name are then logged in the log file and the content of the PDF is read as byte data.

The PDF is opened with the PyMuPDF library and the headings are extracted from each page of the PDF using the `add_headings_to_objects` function. These headings are formatted as notion blocks and saved in an array. The log file records which headings were extracted from which page of the PDF. If a page does not contain a heading, this is also noted.

In addition, all pages of the PDF are converted into images and saved in a directory. The `save_images_to_folde` function is used for this, which saves the pages as PNG files in the output directory. If the directory does not exist, it is created automatically.

Finally, the function `create_notion_page` is called, which creates a new page in the corresponding Notion database. This page contains the previously extracted headings as notion blocks as well as meta information such as the module and the creation date of the lecture. The runtime of the entire operation is calculated and recorded in the log. As soon as the process is complete, the log file is closed and the original page is rendered again.


### index.html
The HTML code describes a web interface for Notion PDF automation. The basic structure consists of a form that allows the user to select a module, upload a PDF file and enter the Notion API secret. The page uses Bootstrap for layout and styling.

The head section contains the bootstrap links for styling and the Notion favicon. The style section defines the design for the page, including a centered layout, a colored background area and specific styles for the buttons and form elements.

The content of the page is structured in the body. There is a heading “Notion PDF Automation” and a central form consisting of three input fields: a drop-down menu for module selection, a file upload field for the PDF lecture notes and an input field for the Notion API secret. A button allows the form to be submitted.

The button click is controlled by JavaScript, whereby the PDF and the module are validated. After submitting the form, the interface is hidden and a loading indicator is shown until the action is completed. If everything is successful, the form is reset and the interface is shown again.


### Dockerfile
The Docker creates a lightweight Python container image that can be run on a Raspberry Pi (armv7). It starts by using a Python 3.9 slim image. First, build arguments for the user and group ID (UID and GID) are defined to create a new user (appuser) and group (appgroup) in the container.

The working directory in the container is set to /app, into which the required files are copied. First, the `requirements.txt` file is copied in and the Python dependencies contained therein are installed with pip. In addition, the poppler utilities required for processing PDF files are installed.

A directory /container_data/logs is created to store log files and the access rights for the user appuser are set correctly. It is then ensured that appuser has complete control over the /app directory.

The container exposes port 5000 so that the Flask app can access it. Finally, the user is changed to appuser and the Flask application is started with the python app.py command.


### requirements.txt
This file contains the packages required for the `app.py` file to run. The file `Dockerfile` defines that the `reqirements.txt` file is copied into the Docker container and the packages contained therein are installed.


### dockerinfo.txt
This file is actually only for me so that I know which command I can use to build and execute the Docker container. Also, in case I want to run the container on another system, so that the permissions for the folders are correct.





