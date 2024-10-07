import os
import fitz  # PyMuPDF
from flask import Flask, render_template, request
from pdf2image import convert_from_bytes
from datetime import datetime
from notion_client import Client
import time


app = Flask(__name__)


# Set the timezone to Germany (CET/CEST)
os.environ['TZ'] = 'Europe/Berlin'
time.tzset()


cs_db_id = "1182c103347081c4bed4c7cd9f159d5f"
itsec_db_id = "123"
algodat_db_id = "456"
dbsysteme_db_id = "789"
presandkomm_db_id = "246"
netz_db_id = "369"


# output_folder = "/container_data/images"  # Folder for images in the Docker container on Raspberry Pi
output_folder = "./images"  # Folder for images in the Docker container in Codespace

# log_file = "/container_data/logs/notion_pdf_automation_log.txt"  #  Log file in the Docker container on Raspberry Pi
log_file = "./notion_pdf_automation_log.txt"  #  Log file in the Docker container in Coespace



def create_notion_page(db_id, array_of_blocks, inputModul, start_time_seconds, current_date, log, notion):
    response = notion.pages.create(
    icon={
        "type": "emoji",
        "emoji": "📝"
    },
    parent={
        "type": "database_id",
        "database_id": db_id
    },
    properties={
        "Thema": {
            "title": [
                {
                    "text": {
                        "content": "Lecture " + str(inputModul) + " generated on " + str(current_date)
                    }
                }
            ]
        },
    },
    children=array_of_blocks
    )
    log.write(str(response) + "\n")
    end_time_seconds = time.time()
    log.write(f"Runtime: {round(end_time_seconds - start_time_seconds, 2)} Seconds\n\n")



def check_which_module_selected(inputModul, log):
    if inputModul == "cs50":
        db_id = cs_db_id
        log.write("Module: Test module CS50\n")
    elif inputModul == "itsec":
        db_id = itsec_db_id
        log.write("Module: IT-Sicherheit\n")
    elif inputModul == "algodat":
        db_id = algodat_db_id
        log.write("Module: Algorithmen und Datenstrukturen\n")
    elif inputModul == "dbsysteme":
        db_id = dbsysteme_db_id
        log.write("Module: Datenbanksysteme\n")
    elif inputModul == "presandkomm":
        db_id = presandkomm_db_id
        log.write("Module: Präsentation und Kommunikation\n")
    elif inputModul == "netz":
        db_id = netz_db_id
        log.write("Module: Netz- und Systemmanagement\n")
    return db_id



# Function to extract the headings from each PDF page, convert them into notion blocks and save them in array_of_blocks
def add_headings_to_objects(doc, array_of_blocks, log):
    # Iterate over all pages in the PDF
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)  # Load the page
        text = page.get_text("text")  # Extract the text

        # The first line is the heading
        lines = text.splitlines()

        if lines:
            heading = lines[0].lower().replace("-", " ").title() #.capitalize()  # Use the first line as the heading
            heading_block = {
            "object": "block",
            "heading_3": {
                "rich_text": [
                    {
                        "text": {
                            "content": heading
                        }
                    }
                ]
            }
            }
            array_of_blocks.append(heading_block)
            log.write(f"Page {page_num + 1}: {heading}\n")

        else:
            log.write(f"Page {page_num + 1}: No heading found\n")



def save_images_to_folder(file_bytes, inputModul, current_date):
    if not os.path.exists(output_folder):
            os.makedirs(output_folder)

    pages = convert_from_bytes(file_bytes)
    for i, page in enumerate(pages):
        page.save(os.path.join(output_folder, str(inputModul) + "_" + str(current_date) + f'_page_{i + 1}.png'), 'PNG')



@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("index.html")
    if request.method == "POST":
        form_data = request.form
        inputModul = form_data.get("inputModul")

        files = request.files
        file = files['inputPDF']

        if inputModul is None:
            return "No module has been selected"
        elif file  is None:
            return "No file has been uploaded"
        else:
            current_date = datetime.now().strftime("%d-%m-%Y")
            start_time_seconds = time.time()

            log = open(log_file, 'a')
            log.write("Automation started on " + str(current_date) + " at " + str(datetime.now().strftime("%H:%M")) + " o'clock\n")

            array_of_blocks = []

            notion = Client(auth=form_data.get("inputSecret"))

            db_id = check_which_module_selected(inputModul, log)

            log.write("PDF Filename: " + str(file.filename) + "\n")

            file_bytes = file.read()

            doc = fitz.open(stream=file_bytes, filetype="pdf")

            add_headings_to_objects(doc, array_of_blocks, log)

            save_images_to_folder(file_bytes, inputModul, current_date)

            create_notion_page(db_id, array_of_blocks, inputModul, start_time_seconds, current_date, log, notion)

            log.close()
            print("The following file was processed successfully: " + str(file.filename))
            return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000) # Docker Container

