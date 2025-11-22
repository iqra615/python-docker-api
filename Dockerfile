# 1. Use an official Python runtime as a parent image
FROM python:3.11-slim

# 2. Set the working directory in the container
WORKDIR /usr/src/app

# 3. Copy the requirements file into the container
COPY requirements.txt .

# 4. Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of the application source code into the container
COPY . .

# 6. Make port 5000 available to the outside world
EXPOSE 5000

# 7. Define environment variable (optional, but good practice)
ENV FLASK_APP=app.py

# 8. Run app.py when the container launches
CMD ["python", "app.py"]