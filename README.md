### s16263 - Sadini Thiranja
# Breast Cancer Classifier - Dockerized ML Project

## 📌 Project Overview

This project trains a Random Forest Classifier to detect breast cancer tumors using the sklearn built-in Breast Cancer Wisconsin dataset.  
Everything is Dockerized, so you can build and run it easily on any machine with Docker installed – no need to install Python or any libraries manually.

---

## ⚙️ Requirements

- **Docker Desktop** must be installed on your computer.  
  Download here: [https://www.docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop)

---

## 🚀 How to Build and Run Locally

Follow these simple steps to run the project on your computer using Docker:

### 1. Open your terminal

Depending on your operating system, open one of the following:

- **Windows**: Open **Command Prompt** or **PowerShell**  
  (Press `Win + R`, then type `cmd` or `powershell`, and hit Enter)
- **macOS/Linux**: Open the **Terminal** application

---

### 2. Go to the project folder

Use the `cd` command to move into the folder where you saved this project.  
This folder should contain the files: `Dockerfile`, `app.py`, `requirements.txt`, etc.

For example, if your project is in a folder called `mlops-docker-project` on your Desktop, run:

    
    cd Desktop/mlops-docker-project


---

## 📦 Build the Docker image:

- This command reads the Dockerfile and creates an image called breast-cancer-ml.
    ```bash
   docker build -t breast-cancer-ml .


---

## 🏃‍♀️ Run the Docker container:

- This will execute your machine learning script inside a container.
    ```bash
   docker run breast-cancer-ml


---

## ✅ What Happens When You Run

- The model will be trained on the breast cancer dataset.
- Accuracy on the test set will be printed
- The trained model and scaler will be saved inside the container as:

    `breast_cancer_model.pkl`
    `scaler.pkl`
---

# 🐞 Docker Troubleshooting (Windows Users)

- If you see the following error when trying to build or run the Docker image:

    `ERROR: error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.`


It means that **Docker Desktop is not running** or your **WSL (Windows Subsystem for Linux)** is outdated.

---

### ✅ How to Fix This

#### 1. Make sure Docker Desktop is installed

- Download Docker Desktop from:  
  [https://www.docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop)

- Choose the version that matches your system:
  - `AMD64` → Most Windows 10/11 PCs
  - `ARM64` → For ARM-based devices (like some Surface laptops)

#### 2. Start Docker Desktop

- Search for **Docker Desktop** in the Start Menu and open it.
- Wait for it to fully start before running Docker commands.

#### 3. Update WSL (Windows Subsystem for Linux)

- Open **Command Prompt** or **PowerShell** as Administrator  
- Run the following command:

    ```bash
    wsl --update
    ```

- Wait for the update to finish.
- Then **restart your computer**.

---

### 🔁 Try your Docker command again

Once WSL is updated and Docker Desktop is running, try rebuilding the image:

  ```bash
    docker build -t breast-cancer-ml .
