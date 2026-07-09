import os
import base64
import mysql.connector
from dotenv import load_dotenv
load_dotenv()

def get_connection():
    try:
        conn=mysql.connector.connect(
            host=os.getenv("DB_HOST1"),
            user=os.getenv("DB_USERNAME1"),
            password=os.getenv("DB_PASSWORD1"),
            database=os.getenv("DATABASE_NAME1")
        )
        return conn
    except Exception as e:
        print("Database Connection Failed:", e)
        return None
    
# -------------------+
# Register Student
# -------------------+

def register_student():
    conn = None
    cursor = None
    try:
        Name=input("Enter student name: ").strip()
        Email=input("Enter email: ").strip()
        Course=input("Enter Course name: ").strip()
        
        if not Name or not Email or not  Course:
            print("Fields cannot be empty.")
            return
        Image_file = input("Enter Image File Name: ").strip()

        if not os.path.exists(Image_file):
            print("Image file not found.")
            return

        with open(Image_file,"rb") as img:
            img_data=img.read()

        encode_img=base64.b64encode(img_data)

        conn = get_connection()

        if conn is None:
            return


        cursor = conn.cursor()

        query="""insert ignore into studentsd(student_name,email,course,profile_pic) 
        values(%s,%s,%s,%s)"""

        values=(Name,Email,Course,encode_img)

        cursor.execute(query, values)
        conn.commit()
        print("Student registered successfully.")



    except Exception as e:
        print(e)




    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()

# ---------------------+
# View All Students
# ---------------------+
def view_student():
    conn = None
    cursor = None
    try:
        conn=get_connection()

        

        if conn is None:
            return
        cursor=conn.cursor()

        query="""select student_id,student_name,email,course  from studentsd"""
        cursor.execute(query)

        students=cursor.fetchall()

        if not students:
            print("No records are found")
            return
        print("----students Records----\n")
        
        for data in students:
            print(f"student_id: {data[0]}")
            print(f"student_name: {data[1]}")
            print(f"Email: {data[2]}")
            print(f"Course: {data[3]}")
            print("-"*20)

    
    except Exception as e :
        print(e)

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()

# ---------------------+
# Search Student
# ---------------------+
def search_student():
    conn = None
    cursor = None

    try:
        st_id=int(input("Enter student id: "))
        conn=get_connection()
        if conn is None:
            return  
        cursor=conn.cursor()

        query="""select student_name,email,course from studentsd where student_id=%s"""
        cursor.execute(query,(st_id,))
        student_data=cursor.fetchone()
        if student_data:
            print("Name: ",student_data[0])
            print("Email: ",student_data[1])
            print("Course: ",student_data[2])

        else:
            print("Student not found by this ID")
    except ValueError:
        print("Invalid Id")
    except Exception as e:
        print(e)
    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


# -------------------------+
# Restore Profile Picture
# -------------------------+
def restore_profile():
    conn = None
    cursor = None
    
    try:
        student_id=int(input("Enter student ID: "))
        conn=get_connection()
        if conn is None:
            return 
        cursor=conn.cursor()

        query="""select profile_pic from studentsd where student_id=%s  """
        cursor.execute(query,(student_id,))

        result=cursor.fetchone()

        if result is None:
            print("student not found")
            return 
        img_data=result[0]

        decode_img=base64.b64decode(img_data)
        file_name = f"restored_student_{student_id}.jpg"

        with open(file_name,"wb") as file:
            file.write(decode_img)
        print("Image restored successfully.")
        print("Saved as:", file_name)

    except ValueError:
        print("Invaild student ID")
            

    except Exception as e:
        print(e)
    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()


# ---------------------+
# Exit
# ---------------------+

while True:
    try:
        print("\n=====Student Registration Portal====")
        print("1 ---> Register Student")
        print("2 ---> View All Students")
        print("3 ---> Search Student")
        print("4 ---> Restore Profile Picture")
        print("5 ---> Exit")

        option=int(input("enter your option: "))
        match option:
            case 1:
                register_student()
            case 2:
                view_student()
            case 3:
                search_student()
            case 4:
                restore_profile()

            case 5:
                print("Exiting......!Thank You")
                break
            case _:
                print("Invaild option enter correct option...Try again! ")
    except ValueError:
        print("Please enter a valid number...")
