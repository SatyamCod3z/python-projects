
# Import libraries
import requests
from bs4 import BeautifulSoup

# Libraries required for sending emails
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Library for working with date and time
import datetime

# Library for accessing environment variables
import os


# Get the current date and time
now = datetime.datetime.now()


# Function to extract top 10 Hacker News stories
def extract_news(url):

    print("Extracting Hacker News stories...")

    # Send a request to the website
    response = requests.get(url, timeout=15)

    # Check whether the request was successful
    response.raise_for_status()

    # Parse the website's HTML content
    soup = BeautifulSoup(response.text, 'html.parser')

    # Create an HTML string for the email content
    cnt = '<b>HN top stories:</b><br><br>'

    # Find the first 10 story titles
    stories = soup.select('.titleline > a')[:10]

    # Add each story title to the email content
    for i, story in enumerate(stories, 1):
        cnt += f'{i}. {story.get_text(strip=True)}<br>'

    # Return the extracted news
    return cnt


# Extract news from Hacker News
cnt = extract_news('https://news.ycombinator.com/')

# Prepare the final email content
content = cnt
content += '<br><br>'
content += '-------'
content += '<br><br>'
content += 'End of message'


# Email server configuration
SERVER = 'smtp.gmail.com'  # Gmail SMTP server address
PORT = 587                 # Port used for secure email communication


# Get email credentials from environment variables
# These values are NOT stored directly in this Python file
FROM = os.getenv('EMAIL_ADDRESS')       # Sender's email address
TO = os.getenv('RECEIVER_EMAIL')        # Receiver's email address
PASS = os.getenv('EMAIL_PASSWORD')     # Google App Password


# Check whether all email credentials are available
if not FROM or not TO or not PASS:
    raise ValueError("Please configure your email environment variables.")


# Create an email message object
msg = MIMEMultipart()

# Set the email subject with the current date
msg['Subject'] = (
    'Top News stories HN [Automated email] '
    + str(now.day) + '-'
    + str(now.month) + '-'
    + str(now.year)
)

# Set sender and receiver email addresses
msg['From'] = FROM
msg['To'] = TO

# Attach the extracted news as HTML content
msg.attach(MIMEText(content, 'html'))


print("Initiating server...")


# Connect to Gmail SMTP server
with smtplib.SMTP(SERVER, PORT) as server:

    # Identify ourselves to the email server
    server.ehlo()

    # Enable TLS encryption
    server.starttls()

    # Identify ourselves again after enabling encryption
    server.ehlo()

    # Log in using email credentials
    server.login(FROM, PASS)

    # Send the email
    server.sendmail(FROM, TO, msg.as_string())


# Display success message
print("Email sent successfully!")
