"""
Headers and authentication with API Ninjas!

ORDER OF OPERATIONS
1. Create a free account at https://api-ninjas.com/register 
2. Click the "Continue with GitHub" button. 
3. GitHub will open a page asking you to authorize API Ninjas. Click "Authorize".
4. On API Ninjas, open your account/profile page (look for "My Account"
   or your name in the top-right corner).
5. Find your API key and click to reveal and copy it. It should be a long 
   string of letters and numbers.
6. In the same folder as this file, create a plain text file named
   api_key.txt. Paste your API key.
7. Activate your .adv virtual environment from your top-level CS foler 
   (source .adv/bin/activate)

NOTES
> Your API key is like a password. Don't share it! Your API key will not
  be added to your GitHub repository as long as you named your text file
  api_key.txt exactly. 
> The API Ninjas free plan allows 3,000 requests per month. Be careful 
  not to put calls inside loops.
> Run this file by typing in the terminal `python3 api_headers.py`
"""

import requests

API_NINJAS_BASE_URL = "https://api.api-ninjas.com"

def load_api_key():
    # helper function -- reads your API key from the file api_key.txt
    with open("api_key.txt", "r") as file:
        return file.read().strip()

# ======================================================================
# MODEL 1 -- Authentication with a header           (about 10 min)
#
# Many APIs need to know WHO is sending each request. To prove who we
# are, we send an API key. The key is not part of the URL. Instead, it is
# sent in a HEADER: extra information that travels along with a request.
# In Python, headers are written as a dictionary.
#
# Call the following functions to answer the questions.
# ======================================================================

def no_key_request():
    # --- a request with no key ---
    print("===== NO KEY =====")
    response = requests.get(API_NINJAS_BASE_URL + "/v2/randomquotes")
    print("status code:", response.status_code)
    print("data:", response.json())

# Q1. Call no_key_request(). What status code did the API send back? What does the
#     data say? (Many APIs use the status code 401 for a missing key. Did
#     this one?)
#
#
#

def wrong_key_request():
    # --- a request with a key that is wrong ---
    print("===== WRONG KEY =====")
    headers = {"X-Api-Key": "this-is-not-a-real-key"}
    response = requests.get(API_NINJAS_BASE_URL + "/v2/randomquotes", headers=headers)
    print("status code:", response.status_code)
    print("data:", response.json())

# Q2. Call wrong_key_request(). Compare it with no_key_request(). How does the API tell you
#     that a key was sent, but it was wrong?
#
#
#

def real_key_request():
    # --- a request with your key ---
    print("===== REAL KEY =====")
    headers = {"X-Api-Key": load_api_key()}
    response = requests.get(API_NINJAS_BASE_URL + "/v2/randomquotes", headers=headers)
    print("status code:", response.status_code)

    # We print only the NAMES of the headers we sent, not the key itself.
    print("headers sent:", list(response.request.headers.keys()))

    data = response.json()
    print("type(data):", type(data))
    print("data:", data)
    print(data[0]["quote"])
    print("  --", data[0]["author"])

# Q3. Call real_key_request(). Which header did YOU add to the request? Which headers
#     were added automatically by the requests library?
#
#
#

# Q4. In load_api_key, why is .strip() needed? 
#     (Feel free to remove it and see what happens!) 
#
#
#

# Q5. Why is it better to keep the key in api_key.txt than to type it 
#     directly into the program?
#
#
#

# Q6. This API is free. Why do you think it still requires a key? What
#     could someone do if they got a copy of your key?
#
#
#


# ======================================================================
# MODEL 2 -- Headers, params, and text responses     (about 10 min)
#
# Most requests need both headers (who you are) and params (what you are
# asking for). The Animals API looks up facts about animal species.
#
# Call the following functions to answer the questions.
# ======================================================================

def animal_facts():
    print("===== ANIMAL FACTS =====")
    input_animal = input("What animal would you like information about? ")

    headers = {"X-Api-Key": load_api_key()}
    params = {"name": input_animal}
    response = requests.get(API_NINJAS_BASE_URL + "/v1/animals", headers=headers, params=params)

    print("url:", response.url)
    print("status code:", response.status_code)
    if response.ok:
        animals = response.json()
        print("type(animals):", type(animals))
        print("number of results:", len(animals))

        first_result = animals[0]
        print("type(first_result):", type(first_result))
    
# Q7. Call animal_facts(). Does the url that was printed contain your API key?
#     How was the key sent instead? Why might it be a bad idea to put a
#     secret key in a URL?
#
#
#

# YOUR TURN: Add a loop to animal_facts() that prints out, on a new line, 
# each key/value pair that is returned for the first result. 
# If the value is another dictionary, you should loop through that dictionary as well.

# For example, for an input of cheetah, the first few lines might look like:
# name: Cheetah
# kingdom: Animalia
# phylum: Chordata
# class: Mammalia
# order: Carnivora


# ======================================================================
# MODEL 3 -- Headers and images                      (about 15 min)
#
# Some APIs return pictures instead of text. We use the Accept header to
# tell the server which type of response we want. We can also check
# the response headers to see what we got back.
#
# Call the following functions to answer the questions.
# ======================================================================

def random_image():
    # --- a random image ---
    print("===== RANDOM IMAGE =====")
    headers = {"X-Api-Key": load_api_key(), "Accept": "image/jpg"}
    response = requests.get(API_NINJAS_BASE_URL + "/v1/randomimage", headers=headers)
    print("status code:", response.status_code)
    print("content type:", response.headers.get("Content-Type"))
    print("type(response.content):", type(response.content))
    print("number of bytes:", len(response.content))
    with open("random.jpg", "wb") as outfile:
        outfile.write(response.content)
    print("saved random.jpg")

# Q8. Call random_image(). What was the status code and the content type of the
#      response? What is the data type of response.content? Open
#      random.jpg to see the picture, and then call random_image() again. Did
#      the picture change?
#
#
#

# Q9. In random_image, the headers dictionary has two entries. What does each
#      one do? Compare "Accept" (a header we SEND) with "Content-Type" (a
#      header we RECEIVE).
#
#
#

def image_without_accept():
    # --- the same request, without the Accept header ---
    print("===== IMAGE WITHOUT ACCEPT =====")
    headers = {"X-Api-Key": load_api_key()}
    response = requests.get(API_NINJAS_BASE_URL + "/v1/randomimage", headers=headers)
    print("status code:", response.status_code)
    print("content type:", response.headers.get("Content-Type"))
    print("type(response.content):", type(response.content))
    print("number of bytes:", len(response.content))
    print("first 100 bytes:", response.content[:100])
    with open("no_accept.jpg", "wb") as outfile:
        outfile.write(response.content)
    print("saved no_accept.jpg")

# Q10. Call image_without_accept(). The status code should be 200, so the request
#      "worked". Now compare it with random_image(). What is the same? What
#      is different about the first 100 bytes? (A real JPEG file starts with
#      the bytes b'\xff\xd8\xff'.) Try to open no_accept.jpg. What happens?
#
#
#
#      The response says its Content-Type is an image, but the body looks
#      like ordinary letters and numbers. When the Accept header is missing,
#      the API sends the picture as text (an encoding called base64) instead
#      of raw bytes. What does this tell you about what the Accept header
#      controls?
#
#
#

def premium_image():
    # --- asking for something the free plan doesn't include ---
    print("===== PREMIUM IMAGE =====")
    headers = {"X-Api-Key": load_api_key(), "Accept": "image/jpg"}
    params = {"category": "wildlife", "width": 300}
    response = requests.get(API_NINJAS_BASE_URL + "/v1/randomimage",
                            headers=headers, params=params)
    print("url:", response.url)
    print("status code:", response.status_code)
    print("content type:", response.headers.get("Content-Type"))
    print("first 200 bytes:", response.content[:200])
    with open("broken.jpg", "wb") as outfile:
        outfile.write(response.content)
    print("saved broken.jpg")


# Q11. Call premium_image(). What was the status code? What do the first 200 bytes
#      say? Try to open broken.jpg. Why can't your computer display it as a
#      picture?
#
#
#

# Q12. A program that saves a response to a file without checking it would
#      have saved a broken file in premium_image. What should a program check
#      BEFORE it saves image data to a file?
#
#
#

def qr_code():
    # --- a QR code ---
    print("===== QR CODE =====")
    headers = {"X-Api-Key": load_api_key(), "Accept": "image/png"}
    params = {"data": "https://api-ninjas.com", "format": "png", "size": 300}
    response = requests.get(API_NINJAS_BASE_URL + "/v1/qrcode",
                            headers=headers, params=params)
    print("url:", response.url)
    print("status code:", response.status_code)
    print("content type:", response.headers.get("Content-Type"))
    with open("qrcode.png", "wb") as outfile:
        outfile.write(response.content)
    print("saved qrcode.png")

# Q13. Call qr_code() and upload qrcode.png to https://scanqr.org/ to scan it.
#      Where does it lead? The params include format "png" and the Accept header is
#      "image/png". What do you think the Accept header would need to be
#      for format "svg"? (Look in the documentation.)
#
#
#

# YOUR TURN: Write a function named make_qr(text, filename) that requests a
#            PNG QR code for text, and uses save_if_ok to save it to
#            filename. Test it with your name or your school's website.

def make_qr(text, filename):
    pass


# Q14. So far, some responses were handled with response.json() and others
#      with response.content. Which kinds of responses used each? What
#      header in the response tells you which kind you received?
#
#
#

# Q15. Look back at the error codes you saw. When a request goes wrong, what
#      three different things can you check to figure out what happened?
#
#
#

# YOUR TURN: Choose a text-based API from the Entertainment or Text categories of
#            the API Ninjas directory (for example, Facts, Dad Jokes, Riddles, 
#            Advice, Rhyme, or Dictionary). Read its documentation page to find 
#            the endpoint URL, the required parameters, and the headers. Then 
#            write a function that uses your chosen endpoint and prints the result 
#            in a nicely formatted way. 



# ======================================================================
# EXTENSIONS
# ======================================================================

# EXTENSION 1 -- Styled QR codes
#   The QR Code API has optional parameters named "fg_color" and
#   "bg_color" (6-digit hex colors such as "00ff00"), and "size". Make a
#   QR code in your school's colors. Does it still scan if the colors
#   are too similar? Why or why not?

# EXTENSION 2 -- Rescue the base64 image
#   The response from image_without_accept() IS a valid picture, just
#   encoded as text. Look up the base64 module and its b64decode function.
#   Use it on response.content to turn the text back into JPEG bytes, and
#   save the result as rescued.jpg. Does it open now?

# EXTENSION 3 -- Make a greeting card generator function
#   Write a function named make_card(name) that saves a random image as
#   <name>.jpg and writes a text file named <name>.txt containing a random
#   quote and its author.
