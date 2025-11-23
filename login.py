import streamlit as st
import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="login",
    autocommit=True
)

cursor=mydb.cursor()

st.title("🎓student login systam")
menu= ["Register", "Login", "View Users","Update", "Delete"]
k = st.sidebar.selectbox("Menu", menu)

if k  == "Register":
     st.subheader("register")
     usearname=st.text_input("usearname")
     password=st.text_input("password",type="password")
     if st.button("register"):
           v = "insert into studentlogin (usearname, password) VALUES (%s, %s)"
           cursor.execute(v, (usearname, password))
           mydb.commit()
           st.success("✅ Registered Successfully") 
elif k == "Login":
    st.subheader("Login")

    usearname=st.text_input("usearname")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        v = "select * from studentlogin WHERE usearname=%s AND password=%s"
        cursor.execute(v, (usearname, password))
        data = cursor.fetchone()

        if data:
            st.success("✅ Login Successful")
        else:
            st.error("❌ Invalid Login")      
elif k == "View Users":
    cursor.execute("select usearname FROM studentlogin")
    h = cursor.fetchall()
    st.table(h)
elif k == "Update":
    st.subheader("Update Password")
    usearname = st.text_input("Enter Username to Update")
    new_pass = st.text_input("New Password", type="password")
    if st.button("Update"):
        v = "update studentlogin set password=%s where usearname=%s"
        cursor.execute(v, (usearname, new_pass))
        st.success("✅ Password Updated")
elif k == "Delete":
    st.subheader("Delete User")

    usearname = st.text_input("Enter Username to Delete")

    if st.button("Delete"):
        v = "delete from studentlogin WHERE usearname=%s"
        cursor.execute(v, (usearname,))
        st.success("✅ User Deleted")    
   
               
