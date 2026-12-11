import requests

url = "http://127.0.0.1:5000/edit"

prompt = "Make this brighter, remove noise and make it sharper."

with open("test.jpg", "rb") as image:

    response = requests.post(
        url,
        files={"image": image},
        data={"prompt": prompt}
    )

if response.status_code == 200:

    with open("edited.jpg", "wb") as output:
        output.write(response.content)

    print("Success!")
    print("Saved as edited.jpg")

else:
    print("Error:", response.status_code)
    print(response.text)