Exit = True
is_started = False
is_stopped = False
while Exit :

   command = input(">").lower()


   if command == "help":
       print('''start - to start the car 
stop - to stop the car
quit - exit ''')


   elif command == "start":

      if not is_started  :
         print("Car started..")
         is_started = True
      else:
          print("Car already started")


   elif command == "stop":

      if not is_stopped :
         print("Car sopped.")
         is_stopped = True
      else :
         print("Car already stopped!")


   elif command == "quit":
       Exit = False

   else :
       print("I don't understand that...")

