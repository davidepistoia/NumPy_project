# File Organizer & Image Data Analyzer

This project is part of my educational journey at **start2impact University**. It is a Python-based tool designed to automate the organization of messy directories and perform preliminary data analysis on image files using **NumPy**.

## 🚀 Overview

The application serves two main purposes:
1.  **Automated File Management**: It scans a target directory, identifies file types (images, documents, audio), and moves them into dedicated subfolders. It also generates a `recap.csv` to keep track of all operations.
2.  **Image Metadata Extraction**: It processes images to extract dimensions (height/width) and calculates the average values for each color channel (R, G, B, Alpha) or grayscale intensity using NumPy's numerical processing capabilities.

## 🛠️ Tech Stack

*   **Language:** Python 3
*   **Libraries:**
    *   `NumPy`: Used for efficient numerical operations and array manipulation of image data.
    *   `Pillow (PIL)`: For image opening and basic processing.
    *   `Pathlib`: For modern, cross-platform file system path management.
    *   `Tabulate`: To generate clean, readable summaries in the console.

## 📋 Features

- **Dynamic Sorting:** Automatically recognizes extensions like `.pdf`, `.png`, `.mp3`, and more.
- **Data Persistence:** Records file moves, including original names and sizes, in a CSV log.
- **Advanced Image Analysis:** 
    - Converts images into NumPy arrays.
    - Computes mean pixel values for R, G, B, and Alpha channels.
    - Displays a formatted table with all extracted information.
