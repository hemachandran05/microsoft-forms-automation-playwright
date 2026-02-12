import requests

FORM_URL = "https://docs.google.com/forms/u/0/d/e/1FAIpQLSfbvk04k3hXS0XL8CiL6PyxedmPYVHj6zwQMW7dER4mFjgc_A/formResponse?pli=1"

questions = [
    "Enter Name: ",
    "Enter Email: ",
    "Enter Phone Number: ",
    "Enter course: ",
    "Enter Department: "
]
answers = []


for q in questions:
    answers.append(input(q))


data = {
    "entry.2005620554": answers[0],   # Name
    "entry.1045781291": answers[1],   # Email
    "entry.1065046570": answers[2],   # Phone
    "entry.1166974658": answers[3],   # Course
    "entry.501082499": answers[4]  # Department
}
response = requests.post(FORM_URL, data=data)


if response.status_code in [200, 302]:
    print("✅ Google Form submitted successfully")
else:
    print("❌ Failed to submit form")
    print("Status Code:", response.status_code)
