import requests

class IRCTC :
    def __init__(self):
      user_input = input("""how would you like to do it ?
      1. cheak the live train status ?
      2. cheak the pnr 
      3. cheak the train schedule of the train ?""")

      if user_input == "1":
          print("live train status")
      elif user_input == "2":
          print("pnr")
      else :
          self.train_schedule()

    def train_schedule(self):
        train_no = input("enter the train number?")
        self.fetch(train_no)

    def fetch(self, train_no):
       data=  requests.get(  "https://api.railradar.in/v1/trains/12222?haltsOnly=true",
    headers={"Authorization": "api key put here "},)

       data = data.json()
       print(data)

obj = IRCTC()






