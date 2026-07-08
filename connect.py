import mysql.connector

DB_CONFIG={
    'host':'00.00.00.0000',
    'port':'0000',
    'database':'Harshit_techpile_etl',
    'user':'Harshit_techpile_etl',
    'password':'your password'
}
def get_connection():

     try:
         con= mysql.connector.connect(**DB_CONFIG)
         if con.is_connected():
          print("++++++++++++++CONNECTED++++++++++++++++")
          return con
         else:
          raise Exception("Connected Error")
          return False
     except Exception as e:

        print(f"Error:{e}")    
        
     
if __name__== '__main__':
   get_connection()

