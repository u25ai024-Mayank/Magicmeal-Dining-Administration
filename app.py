from tkinter import*
import mysql.connector as mycon
from tkinter import messagebox
from tkinter.messagebox import askyesno
import random
from datetime import *
from tkinter.simpledialog import askstring
import matplotlib.pyplot as plt
import numpy as np
root=Tk()
root.title("MAGIC MEAL")
root.geometry("1000x667")
bk=PhotoImage(file="backg.png")
labela = Label(root,image=bk)
labela.place(x=0, y =0)
labelb= Label(root, text = "MAGIC MEAL" ,font=("Gabriola",80))
labelb.pack(pady = 50)
global label1,button1
label1= Label(root,text="Welcome", font =("Gabriola",50))
label1.pack(pady=50)
label1.place(x=400,y=300)
con=mycon.connect(host='localhost',user='root',password='mayank09',database='magicmeal')
mycursor=con.cursor()
mycursor.execute('Delete from menu;')
con.commit()
insertion="INSERT INTO menu(Food_Name, Food_Type, Food_Code, Price) VALUES (%s,%s,%s,%s,%s)"
food_items=[('1','Cheese kabab','starters','101','100'), ('2','Dry Manchurian','starters','102','150'),('3','Spicy Manchurian','starters','103','170'),('4','Lolly pop dry','starters','104','100'),('5','Paneer chilli','starters','105','200'),('6','Corn chaat','starters','106','50'),('7','Aloo chaat','starters','107','50'),('8','Sev puri','starters','108','50'),('9','Dahi Puri','starters','109','50'),('10','Veg kofta','starters','110','50')
,('11','Spring roll','starters','111','50'),('88','Jalebi Kesar Rabdi','Dessert','188','200'),('89','Kalakand','Dessert','189','150'),('90','Falooda','Dessert','190','200'),('91','Kheer','Dessert','191','100'),('92','Nankhatai','Dessert','192','120'),('93','Rasmalai','Dessert','193','150'),('94','Peda','Dessert','194','200'),('95','Modak','Dessert','195','150')]
mycursor.executemany(insertion, food_items)
con.commit()

def main_menu():
      label1.destroy()
      labelb.destroy()
      button1.destroy()
      global label2,button2,button_manager,exit_button
      label2=Label(root ,text="Welcome", font=("Gabriola",60))
      label2.pack()
      label2.place(x=360,y=70)
      button2=Button(root,text="Customer" ,bg='#273b7a',fg='white', font=('Bold', 15), command=lambda:[cust_main(),label2.destroy(),button2.destroy(),exit_button.destroy(),button_manager.destroy()])
      button2.pack(pady=50)
      button2.place(x=450,y=280)
      button_manager=Button(root,text="Manager" ,bg='#273b7a',fg='white', font=('Bold', 15),command=lambda:[label2.destroy(),button2. destroy(),button_manager.destroy(),exit_button.destroy(),login()])
      button_manager.pack(pady=50)
      button_manager.place(x=450,y=350)

      def close():
            root.destroy()
      exit_button=Button(root,text = "Exit" ,bg='#273b7a',fg='white', font=('Bold', 15),command=close)
      exit_button.place(x=470,y=450)

def graph():        
            
            qry='select dish_name,sum(qty),monthname(curdate()) from orders where monthname(order_date)=monthname(curdate()) group by dish_name order by sum(qty) desc;'
            mycursor.execute(qry)
            topd=mycursor.fetchall()
            dname=[]
            u=topd[0][1]
            v=topd[1][1]
            w=topd[2][1]
            x=topd[3][1]
            y=topd[4][1]
            qty=[u,v,w,x,y]
            u=0
            for a in topd:
                  if u<5:
                        dname.append(a[0])
                        u+=1
            plt.bar(dname,qty,width=0.25)
            plt.xlabel('Most ordered dishes')
            plt.ylabel('Total plates ordered')
            plt.title("Trending Dishes(%s)"%(topd[0][2]))
            plt.show() 

def cust_main():
      global label5,button9,z
      z=1
      label5=Label(root,text="Welcome ",font=('Gabriola',60))
      label5.place(x=360,y=70)

      def cust_login():
            global label20,label21,user_cust,label22,options,subm,table_list,phonel,phone_entry,var1
            label20=Label(root,text="Book a table",font=('Gabriola',60))
            label20.place(x=360,y=70)
            label21=Label(root,text="Enter your Name  :",font=("Arial",15))
            label21.place(x=280,y=280)
            user_cust=Entry(root,width=20,font=('Arial',15))
            user_cust.place(x=530,y=280)
            phonel=Label(root,text="Contact No. :",font=("Arial",15))
            phonel.place(x=280,y=345)
            phone_entry=Entry(root,width=20,font=('Arial',15))
            phone_entry.place(x=530,y=345)
            label22=Label(root,text="Available Tables :",font=("Arial",15))
            label22.place(x=280,y=410)
            table_list=['Spice','Ramen','Olive','Crepe','Cumin','Thyme','Maple']
            mycursor.execute('select distinct table_name from orders where table_name is not null;' )
            names=mycursor.fetchall()
            for c in names:
                  table_list.remove(str(c)[2: 7])
            table_name=StringVar()
            options=OptionMenu(root,table_name,*table_list)
            options.place(x=550,y=410)
            options.config(width=15)
            button18=Button(root,text='Back',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label20.destroy(),label21.destroy(),user_cust.destroy(),label22.destroy(),
            options.destroy(),subm.destroy(),button18.destroy(),phonel.destroy(),phone_entry.destroy(),cust_main()])
            button18.place(x=220,y=500)
            def booking():
                  if user_cust.get()=='' or phone_entry.get()=='' or table_name.get()=='':
                        messagebox.showinfo("Null value","All the columns are necessary")
                        root.withdraw(),root.deiconify()
                  elif len(phone_entry.get())!=10:
                        messagebox.showinfo("Invalid Phone No.","Phone number must be 10 digits")
                        root.withdraw(),root.deiconify()
                  else:
                        label5.destroy(),button9.destroy(),cust_menu.destroy(),cust_entry.destroy(),cust_order.destroy(),trend.destroy()
                        custid=random.choice(range(1000,9999))
                        qry='insert into customer values(%s,%s,%s,%s,curdate(),0);'
                        val=[custid,user_cust.get(),table_name.get(),phone_entry.get()]
                        mycursor.execute(qry,val)
                        con.commit()
                        qry='insert into orders(custid,table_name) values(%s,%s);'
                        val=[custid,table_name.get()]
                        mycursor.execute(qry,val)
                        con.commit()
                        messagebox.showinfo('Hii %s' %(user_cust.get()),'Your unique identification id is %s. You can use it to place orders via Placing Order section. Thank You!!' %(custid))
                        label20.destroy(),label21.destroy(),user_cust.destroy(),label22.destroy(),options.destroy(),subm.destroy(),button18.destroy(),phonel.destroy(),phone_entry.destroy(),cust_main()
            subm=Button(root,text='Book table for me',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[booking()])
            subm.place(x=425,y=500)

      def cust():
            global button19,place_order,modify_order,view_order,table_list,naming
            naming=Label(root,text="Welcome %s"%(naming_use),font=('Gabriola',40))
            naming.place(x=300,y=70)
            def accept():
                  global selectft,category2,button27,button28
                  selectft=Label(root,text="Select Food Category",font=('Gabriola',40))
                  selectft.place(x=300,y=70)
                  cat_opt=['Starters','Soft Drinks','Main Course','Snacks','Dessert']
                  cate=StringVar()
                  category2=OptionMenu(root,cate,*cat_opt)
                  category2.place(x=490,y=290)
                  category2.config(width=15)
                  button27=Button(root,text= "Show dishes",bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[food_item()])
                  button27.place(x=520,y=450)
                  button28=Button(root,text="Back",bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[selectft.destroy(),category2.destroy(),button27.destroy(),button28.destroy(),cust()])
                  button28.place(x=220,y=500)
                  def food_item():
                        global ft
                        ft=str(cate.get())
                        if ft=='':
                                    messagebox.showinfo("No selection","Please choose food category to place order.")
                                    root.withdraw(),root.deiconify()
                        else:
                                    root.withdraw()
                                    qry="select food_name from menu where food_type =%s;"
                                    val=[ft]
                                    mycursor.execute(qry,val)
                                    rec=mycursor.fetchall()
                                    ord_list=[]
                                    qry="select price from menu where food_type=%s;"
                                    val=[ft]
                                    mycursor.execute(qry,val)
                                    pr=mycursor.fetchall()
                                    pr_list=[]
                                    for b in pr:
                                          pr_list.append(str(b[0]))
                                    for b in rec:
                                          ord_list.append(str(b[0]))
                                    type1=Toplevel()
                                    type1.title("MAGIC MEAL")
                                    type1.geometry("1100x667")
                                    label24=Label(type1,text="Order from %s"%(ft),font=('Gabriola',48))
                                    label24.place(x=390,y=0)
                                    label25=Label(type1,text="Select the dishes which you want to order.",font=("Arial",20))
                                    label25.place(x=300,y=115)
                                    dish_naam=''
                                    def order_confirm(dish_naam):
                                          global ft
                                          today_date=datetime.today()
                                          dtt=str(today_date)[0:10]
                                          qty=askstring('%s'%(dish_naam),'Enter the quantity.')
                                          if qty:
                                                 qry='select price from menu where food_name=%s'
                                                 val=[dish_naam]
                                                 mycursor.execute(qry,val)
                                                 price=mycursor.fetchall()
                                                 samay = datetime.now()
                                                 if str(price[0])[3]==',':
                                                       qry="insert into orders values (%s,%s,%s,%s,%s,%s,%s,%s);"
                                                       val=[int(y),z,dish_naam,int(qty),int(str(price[0])[1:3]),int(qty)*int(str(price[0])[1:3]),str(samay)[11:19],dtt]                                                
                                                       mycursor.execute(qry,val)
                                                       con.commit()
                                                       if ft=='Soft Drinks':
                                                             messagebox.showinfo('Order placed','%s bottles/cans of %s ordered.'%(int(qty),dish_naam))
                                                       elif ft=='Snacks':
                                                             messagebox.showinfo('Order placed','%s plates/packets of %s ordered.'%(int(qty),dish_naam))
                                                       else:
                                                             messagebox.showinfo('Order placed','%s plates of %s ordered.'%(int(qty),dish_naam))
                                                 else:                                                            
                                                       qry="insert into orders values (%s,%s,%s,%s,%s,%s,%s,%s);"
                                                       val=[int(y),z,dish_naam,int(qty),int(str(price[0])[1:4]),int(qty)*int(str(price[0])[1:4]),str(samay)[11:19],dtt]                                                
                                                       mycursor.execute(qry,val)
                                                       con.commit()
                                                       if ft=='Soft Drinks':
                                                             messagebox.showinfo('Order placed','%s bottles/cans of %s ordered.'%(int(qty),dish_naam))
                                                       elif ft=='Snacks':
                                                             messagebox.showinfo('Order placed','%s plates/packets of %s ordered.'%(int(qty),dish_naam))
                                                       else:
                                                             messagebox.showinfo('Order placed','%s plates of %s ordered.'%(int(qty),dish_naam))
                                    button_dict = {}
                                    s=170
                                    u=200
                                    for a in ord_list:
                                          def action(x=a):
                                                return order_confirm(x)
                                          
                                          if ord_list.index(a)>=8:
                                                s=680
                                                if ord_list.index(a)==8:
                                                      u=200
                                          button_dict[a] = Button(type1, text = a,command=action,font=17,width=15)
                                          button_dict[a].place(x=s,y=u)
                                          u+=50
                                          
                                    s=380
                                    u=200
                                    button_dict2={}
                                    for a in ord_list:
                                          if ord_list.index(a)>=8:
                                                s=880
                                                if ord_list.index(a)==8:
                                                      u=200
                                          k=pr_list[ord_list.index(a)]
                                          button_dict2[a]=Label(type1,text=k,font=("Arial",17))
                                          button_dict2[a].place(x=s,y=u)
                                          u+=50
                                    button29=Button(type1,text="Back",bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[type1.withdraw(),root.deiconify()])
                                    button29.place(x=460,y=600)
                     
            def view():
                  global label26,itemsr,qtyr,pricer,valuer,items_listr,qty_listr,price_listr,val_listr
                  label26=Label(root,text="Your Orders",font=('Gabriola',40))
                  label26.place(x=300,y=70)
                  itemsr=Label(root,text='Items',font=("Arial",10))
                  itemsr.place(x=350,y=210)
                  qtyr=Label(root,text='Qty',font=("Arial",10))
                  qtyr.place(x=580,y=210)
                  pricer=Label(root,text='Price',font=("Arial",10))
                  pricer.place(x=670,y=210)
                  valuer=Label(root,text='Total amount',font=("Arial",10))
                  valuer.place(x=730,y=210)
                  items_listr=Listbox(root,height=10,width=33,font=20)
                  items_listr.place(x=200,y=230)
                  qty_listr=Listbox(root,height=10,width=8,font=20)
                  qty_listr.place(x=550,y=230)
                  price_listr=Listbox(root,height=10,width=8,font=20)
                  price_listr.place(x=640,y=230)
                  val_listr=Listbox(root,height=10,width=8,font=20)
                  val_listr.place(x=730,y=230)
                  qry='select dish_name,sum(qty),price,sum(total_price) from orders where custid=%s and (table_name=%s and qty is not null) group by dish_name  ;'
                  val=[y,z]
                  mycursor.execute(qry,val)
                  dish_names=mycursor.fetchall()
                  tot_amt=0
                  for k in dish_names:
                        items_listr.insert(END,k[0])
                        qty_listr.insert(END,k[1])
                        price_listr.insert(END,k[2])
                        val_listr.insert(END,k[3])
                        tot_amt+=k[3]
                  button30=Button(root,text='Back',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label26.destroy(),itemsr.destroy(),qtyr.destroy(),pricer.destroy(),valuer.destroy(),
                  items_listr.destroy(),qty_listr.destroy(),price_listr.destroy(),val_listr.destroy(),button30.destroy(),cust()])
                  button30.place(x=220,y=500)

            def cancel():
                  root.withdraw()
                  cl=Toplevel()
                  cl.title("MAGIC MEAL")
                  cl.geometry("1100x667")

                  label27=Label(cl,text="Cancel Orders",font=('Gabriola',40))
                  label27.place(x=300,y=0)
                  label28=Label(cl,text="You can only cancel order within 10 minutes.",font=('Gabriola',25))
                  label28.place(x=250,y=75)
                  label29=Label(cl,text="Press the cross button to cancel order.",font=('Gabriola',25))
                  label29.place(x=250,y=140)
                  itemsr=Label(cl,text='Items',font=("Arial",10))
                  itemsr.place(x=350,y=200)
                  qtyr=Label(cl,text='Qty',font=("Arial",10))
                  qtyr.place(x=580,y=200)
                  pricer=Label(cl,text='Price',font=("Arial",10))
                  pricer.place(x=670,y=200)
                  items_listr=Listbox(cl,height=15,width=33,font= 20)
                  items_listr.place(x=200,y=220)
                  qty_listr=Listbox(cl,height=15,width=8,font=20)
                  qty_listr.place(x=550,y=220)
                  price_listr=Listbox(cl,height=15,width=8,font=20)
                  price_listr.place(x=640,y=220)
                  qry='select dish_name,sum(qty),price,sum(total_price) from orders where custid=%s and (table_name=%s and qty is not null) group by dish_name  ;'
                  val=[y,z]
                  mycursor.execute(qry,val)
                  dish_names=mycursor.fetchall()
                  ord_dish=[]
                  for k in dish_names:
                        items_listr.insert(END,k[0])
                        ord_dish.append(k[0])
                        qty_listr.insert(END,k[1])
                        price_listr.insert(END,k[2])
                  button31=Button(cl,text='Back',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[cl.destroy(),root.deiconify()])
                  button31.place(x=250,y=600)
                  def order_cancel(dish_naam):
                        qry='select time+1000 from orders where custid=%s and dish_name=%s ;'
                        val=[int(y),dish_naam]
                        mycursor.execute(qry,val)
                        dish_cancel=mycursor.fetchall()
                        samay = datetime.now()
                        cur=str(samay)[11:13]+str(samay)[14:16]+str(samay)[17:19]
                        t=0
                        if str(dish_cancel[0])[6]==',':
                              t=int(str(dish_cancel[0])[1:6])
                        else:
                              t=int(str(dish_cancel[0])[1:7])
                        if t>int(cur):
                              answer= askyesno(title='Confirmation',message = 'Are you sure you want to cancel your order of %s?' %(dish_naam))
                              if answer:
                                    qry='delete from orders where custid=%s and (table_name=%s and dish_name=%s);'
                                    val=[y,z,dish_naam]
                                    mycursor.execute(qry,val)
                                    con.commit()
                                    root.deiconify(),cl.destroy(),cancel()
                        else:
                              messagebox.showinfo("Order Cancellation Failed","You can only cancel order within 10 minutes of placement.")
                              cl.withdraw(),cl.deiconify()
                  u=216
                  button_dict3={}
                  for a in ord_dish :
                        def action(x=a):
                              return order_cancel(x)

                        button_dict3[a] = Button(cl, text = 'x',fg='red',command=action,font=('Bold',12),height=1,width=1,bd=0,activebackground='grey')
                        button_dict3[a].place(x=745,y=u)
                        u+=25
                                                                                     
            place_order=Button(root,text='Order Something',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[naming.destroy(),show_orders.destroy(),place_order.destroy(),view_order.destroy(),
            modify_order.destroy(),accept()])
            place_order.place(x=250,y=250)
            show_orders=Button(root,text='View Orders',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[show_orders.destroy(),naming.destroy(),place_order.destroy(),view_order.destroy(),
            modify_order.destroy(),view()])
            show_orders.place(x=630,y=250)
            modify_order=Button(root,text='Cancel order',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[cancel()])
            modify_order.place(x=250,y=325)
            view_order=Button(root,text='Back to main screen',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[show_orders.destroy(),naming.destroy(),place_order.destroy(),view_order.destroy(),
            modify_order.destroy(),cust_main()])
            view_order.place(x=250,y=400)
      def id_login():
            global label23,table_ch,table_options, id_get,id_entry,button20,button21,table_list,t_name
            table_ki_list=['Spice','Ramen','Olive','Crepe','Cumin','Thyme','Maple']
            table_list=['Spice','Ramen','Olive','Crepe','Cumin','Thyme','Maple']
            mycursor.execute('select distinct table_name from orders where table_name is not null;' )
            names=mycursor.fetchall()
            if names==[]:
                  messagebox.showinfo('No tables booked','Please book the table first to order dishes.')
                  root.withdraw(),root.deiconify()
            else:
                  label5.destroy(),button9.destroy(),cust_menu.destroy(),cust_entry.destroy(),cust_order.destroy(),trend.destroy()
                  for c in names:
                        table_list.remove(str(c)[2: 7])
                  for d in table_list:
                        table_ki_list.remove(d)
                  label23=Label(root,text="Welcome",font=('Gabriola',60))
                  label23.place(x=360,y=70)
                  table_ch=Label(root,text="Select your Table Name :",font=("Arial",15))
                  table_ch.place(x=220,y=360)
                  t_name=StringVar()
                  table_options=OptionMenu(root,t_name,*table_ki_list)
                  table_options.place(x=550,y=360)
                  table_options.config(width=15)
                  id_get=Label(root,text="Enter your id :",font=("Arial",15))
                  id_get.place(x=250,y=280)
                  id_entry=Entry(root,width=20,font=('Arial',15))
                  id_entry.place(x=480,y=280)
                  def id_check():
                        global naming_use,y,z
                        qry='select distinct custid from orders where table_name= %s;'
                        val=[t_name.get()]
                        mycursor.execute(qry,val)
                        d=mycursor.fetchone()
                        if str(d)[1:5]==id_entry.get():
                              qry="select name from customer where custid=%s;"
                              val=[id_entry.get()]
                              y=id_entry.get()
                              z=t_name.get()
                              mycursor.execute(qry,val)
                              naming_use=mycursor.fetchone()
                              label23.destroy(),table_ch.destroy(),table_options.destroy(), id_get.destroy(),id_entry.destroy(),button20.destroy(),button21.destroy()
                              cust()                       
                        else:
                              messagebox.showinfo('Invalid entry','Incorrect ID entered for the desired table!! Please try again.')
                              root.withdraw(),root.deiconify()
                  button21=Button(root,text='Submit',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[id_check()])
                  button21.place(x=425,y=460)
                  button20=Button(root,text='Back',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label23.destroy(),table_ch.destroy(),table_options.destroy(), id_get.destroy(),
                  id_entry.destroy(),button20.destroy(),button21.destroy(),cust_main()])
                  button20.place(x=220,y=500)



                  
            
      cust_menu=Button(root,text='Menu',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label5.destroy(),button9.destroy(),cust_menu.destroy(),cust_order.destroy(),
      cust_entry.destroy(),trend.destroy(),menu()])
      cust_menu.place(x=250,y=250)
      cust_entry=Button(root,text='Book a table',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label5.destroy(),button9.destroy(),cust_menu.destroy(),cust_entry.destroy(),
      cust_order.destroy(),trend.destroy(),cust_login()])
      cust_entry.place(x=250,y=325)
      cust_order=Button(root,text='Placing Order & updation',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[id_login()])
      cust_order.place(x=250,y=400)
      trend=Button(root,text='Trendy Dishes',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[graph()])
      trend.place(x=550,y=250)
      button9=Button(root,text='Back',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label5.destroy(),button9.destroy(),cust_menu.destroy(),cust_entry.destroy(),
      cust_order.destroy(),trend.destroy(),main_menu()])
      button9.pack(pady=50)
      button9.place(x=250,y=490)
      

def login():
      global label4,button6,button7,name,user ,passwd,pwd,button11,z
      z=2
      label4=Label(root,text='Manager',font=('Gabriola',60))
      label4.pack()
      label4.place(x=380,y=70)

      name=Label( root,text="NAME  :",font=("Arial",15))
      name.place(x=380,y=280)
      user=Entry( root,width=10,font=('Arial',15))
      user.place(x=530,y=280)
      passwd=Entry( root,width=10,font=('Arial',15), show ='*')
      passwd.place(x=530,y=330)
      pwd=Label( root,text="PASSWORD:",font=('Arial',15))
      pwd.place(x=380,y=330)

      def check():
            userid =user.get()
            password = passwd.get()
            if userid=='a' and password=='a':
                  button6.destroy()
                  button7.destroy()
                  messagebox.showinfo("Correct password","Click on Next to continue!!")
                  button11=Button(root,text='Next',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label4.destroy(),button6.destroy(),button7.destroy(),name.destroy(),user.destroy() ,
                                                      passwd.destroy(),pwd.destroy(),button11.destroy(),manager()])
                  button11.pack(pady=50)
                  button11.place(x=465,y=475)
            else:
                  messagebox.showinfo("Invalid details","Name or Password not correct!! Please enter valid login info.")
                  root.withdraw(),root.deiconify()
            
      button6=Button(root,text='Login',bg='#273b7a',fg='white',font=('Bold',15),command=check)
      button6.pack(pady=50)
      button6.place(x=455,y=450)

      button7=Button(root,text='Back',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label4.destroy(),button6.destroy(),button7.destroy(),name.destroy(),user.destroy() ,
      passwd.destroy(),pwd.destroy(),main_menu()])
      button7.pack(pady=50)
      button7.place(x=455,y=500)

def manager():
      global label6,button10,menu_button,update_button,bill_button,mg,label7,prevc,button32
      
      label6=Label(root,text="Welcome Sir",font=('Gabriola',55))
      label6.place(x=380,y=70)
      
      button10=Button(root,text='Home Screen',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label6.destroy(),button10.destroy(),menu_button.destroy(),update_button.destroy(),
      bill_button.destroy(),prevc.destroy(),button32.destroy(),main_menu()])
      button10.place(x=250,y=490)
      
      menu_button=Button(root,text='Menu',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label6.destroy(),button10.destroy(),menu_button.destroy(),
      update_button.destroy(),bill_button.destroy(),prevc.destroy(),button32.destroy(),menu()])
      menu_button.place(x=250,y=250)

      update_button=Button(root,text='Update Menu',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label6.destroy(),button10.destroy(),menu_button.destroy(),
      update_button.destroy(),bill_button.destroy(),prevc.destroy(),button32.destroy(),update()])
      update_button.place(x=250,y=325)

      bill_button=Button(root,text='Billing',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[billing()])
      bill_button.place(x=250,y=400)

      prevc=Button(root,text='All Customer Details',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[allcust(),root.withdraw()])
      prevc.place(x=550,y=250)

      def plot():
            global cur5,button33,button34,button35,label30
            label30=Label(root,text="Graphical Info",font=('Gabriola',55))
            label30.place(x=380,y=70)
            cur5=Button(root,text='Top 5 dishes in this month',bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[graph()])
            cur5.place(x=250,y=250)
            def tot_sales():
                  qry='select monthname(visiting_date),sum(total_bill) from customer group by monthname(visiting_date) order by visiting_date asc;'
                  mycursor.execute(qry)
                  revenue=mycursor.fetchall()
                  month_list=[]
                  sale=[]
                  for a in revenue:
                        month_list.append(a[0])
                        sale.append(a[1])
                  plt.plot(month_list,sale)
                  plt.xlabel('Months')
                  plt.ylabel('Total sales')
                  plt.title("Month-wise sales")
                  plt.show()
            button34=Button(root,text="Monthly total sales",bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[tot_sales()])
            button34.place(x=250,y=325)
            def bar():
                  food_list=['Ice cream','Popcorn','Spicy Noodles']
                  ic_list=[]
                  pop_list=[]
                  nd_list=[]
                  for a in food_list:
                        qry="select monthname(order_date),sum(qty),price from orders where dish_name =%s group by monthname(order_date);"
                        val=[a]
                        mycursor.execute(qry,val)
                        revenue=mycursor.fetchall()
                        if a=='Ice cream':
                              for c in range(len(revenue)):
                                    ic_list.append(revenue[c][1] *revenue[c][2])
                        if a=='Popcorn':
                              for c in range(len(revenue)):
                                    pop_list.append(revenue[c][1]*revenue[c][2])
                        if a=='Spicy Noodles':
                              for c in range(len(revenue)):
                                    nd_list.append(revenue[c][1]*revenue[c][2])
                  month=[]
                  for c in range(len(revenue)):
                        month.append(revenue[c][0])
                  X=np.arange(len(revenue))
                  plt.bar(X,ic_list,width=0.25,label='Ice Cream')
                  plt.bar(X+0.25,pop_list,width=0.25,label='Popcorn')
                  plt.bar(X+0.5,nd_list,width=0.25,label='Spicy Noodles')
                  plt.legend()
                  plt.xticks(X+0.25,month)
                  plt.xlabel('Months')
                  plt.ylabel('Total sales')
                  plt.title("Month-wise sales")
                  plt.show()
            button36=Button(root,text="Monthly sales of top 3 dishes",bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[bar()])
            button36.place(x=550,y=250)
            button33=Button(root,text="Back",bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[cur5.destroy(),button33.destroy(),button34.destroy(),button36.destroy(),
            label30.destroy(),manager()])
            button33.place(x=250,y=400)
      button32=Button(root,text="Graphs",bg='#273b7a',fg='white',font=('Bold',15),command=lambda:[label6.destroy(),button10.destroy(),menu_button.destroy(),update_button.destroy(),
      bill_button.destroy(),prevc.destroy(),button32.destroy(),plot()])
      button32.place(x=550,y=325)
      
def menu():

      label8=Label(root,text='Menu',font=('Gabriola',55))
      label8.place(x=410,y=20)
      assign=Label(root,text='Assigned Food codes ',font=('Gabriola',20))
      assign.place(x=580,y=110)
      
      def starter():

                            starter_screen=Toplevel()
                            starter_screen.title("MAGIC MEAL")
                            starter_screen.geometry("1000x667")                            

                            label=Label(starter_screen,text='Starters',font=('Gabriola',80))
                            label.place(x=400,y=25)
                            
                            food_code=Label(starter_screen,text='Food Code',font=(30))
                            food_code.place(x=69,y=180)
                            food_name=Label(starter_screen,text='Food Name',font=(30))
                            food_name.place(x=250,y=180)
                            price_name=Label(starter_screen,text='Price(in Rs)',font=(30))
                            price_name.place(x=450,y=180)

                            food_code2=Label(starter_screen,text='Food Code',font=(30))
                            food_code2.place(x=580,y=180)
                            food_name2=Label(starter_screen,text='Food Name',font=(30))
                            food_name2.place(x=730,y=180)
                            price_name2=Label(starter_screen,text='Price(in Rs)',font=(30))
                            price_name2.place(x=890,y=180)
                            
                            mycursor.execute('select food_code from menu where food_type ="Starters"  and food_code<=110 ;')
                            Food_Code=mycursor.fetchall()
                            
                            d=230
                            s=80
                            
                            for a in Food_Code:
                                text1=Label(starter_screen,font=(30),text=a)
                                text1.place(x=s,y=d)
                                d+=40
                            mycursor.execute('select food_name from menu where food_type ="Starters"  and food_code<=110 ;')
                            Food_Name=mycursor.fetchall()

                            d=230
                            s=200
                            for a in Food_Name:
                                text2=Label(starter_screen,font=(30),text=a)
                                text2.place(x=s,y=d)
                                d+=40
                            mycursor.execute('select price from menu where food_type ="Starters"  and food_code<=110 ;')
                            Price=mycursor.fetchall()

                            d=230
                            s=490
                            for a in Price:     
                                text3=Label(starter_screen,font=(30),text=a)
                                text3.place(x=s,y=d)
                                d+=40
                               
                            mycursor.execute('select food_code from menu where food_type ="Starters"  and food_code>110 ;')
                            Food_Code=mycursor.fetchall()
                        
                            d=230
                            s=600
                            for a in Food_Code:
                                 
                                text4=Label(starter_screen,font=(30),text=a)
                                text4.place(x=s,y=d)
                                d+=40
                            mycursor.execute('select food_name from menu where food_type ="Starters"  and food_code>110;')
                            Food_Name=mycursor.fetchall()

                            d=230
                            s=700
                            for a in Food_Name:
                                 
                                text5=Label(starter_screen,font=(30),text=a)
                                text5.place(x=s,y=d)
                                d+=40
                            mycursor.execute('select price from menu where food_type ="Starters" and food_code>110 ;')
                            Price=mycursor.fetchall()

                            d=230
                            s=914
                            for a in Price:
                                 
                                text6=Label(starter_screen,font=(30),text=a)
                                text6.place(x=s,y=d)
                                d+=40

                            button12=Button(starter_screen,text ="Back",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.deiconify(),starter_screen.destroy()])
                            button12.place(x=700,y=600) 
                                
      starters = Button(root, text = "Delectable Starters",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.withdraw(),starter()])
      starters.pack(pady = 50)
      starters.place(x=160,y=200)
      adj1=Label(root,text='Delicious and enjoyable',font=(25))
      adj1.place(x=370,y=205)
      stcode=Label(root,text='101  -  120',font=(30))
      stcode.place(x=620,y=200)
      def decision():
            if z==1:
                  cust_main()
            else:
                   manager()     
      back=Button(root,text ="Back",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[starters.destroy(),softies.destroy(),snack.destroy(),main_course.destroy(),dessert.destroy(),
      back.destroy(),assign,stcode.destroy(),softycode.destroy(),maincode.destroy(),snackscode.destroy(),descode.destroy(),assign.destroy(),label8.destroy(),adj1.destroy(),adj2.destroy(),
      adj3.destroy(),adj4.destroy(),adj5.destroy(),decision()])
      back.place(x=220,y=500)

      def softy():
            
            softy_screen=Toplevel()
            softy_screen.title("MAGIC MEAL")
            softy_screen.geometry("1000x667")        
            label=Label(softy_screen,text='Soft Drinks',font=('Gabriola',80))
            label.place(x=320,y=20)
                            
            food_code=Label(softy_screen,text='Food Code',font=(30))
            food_code.place(x=130,y=180)
            food_name=Label(softy_screen,text='Food Name',font=(30))
            food_name.place(x=280,y=180)
            price_name=Label(softy_screen,text='Price(in Rs)',font=(30))
            price_name.place(x=450,y=180)

            food_code2=Label(softy_screen,text='Food Code',font=(30))
            food_code2.place(x=580,y=180)
            food_name2=Label(softy_screen,text='Food Name',font=(30))
            food_name2.place(x=730,y=180)
            price_name2=Label(softy_screen,text='Price(in Rs)',font=(30))
            price_name2.place(x=890,y=180)
            mycursor.execute('select food_code from menu where food_type ="Soft Drinks" and food_code<=130;')
            Food_Code=mycursor.fetchall()
                        
            d=230
            s=150
                            
            for a in Food_Code:                              
                                text1=Label(softy_screen,font=(30),text=a)
                                text1.place(x=s,y=d)
                                d+=40
            mycursor.execute('select food_name from menu where food_type ="Soft Drinks"  and food_code<=130 ;')
            Food_Name=mycursor.fetchall()

            d=230
            s=250
            for a in Food_Name:                        
                                text2=Label(softy_screen,font=(30),text=a)
                                text2.place(x=s,y=d)
                                d+=40
            mycursor.execute('select price from menu where food_type ="Soft Drinks"  and food_code<=130 ;')
            Price=mycursor.fetchall()

            d=230
            s=480
            for a in Price:                               
                                text3=Label(softy_screen,font=(30),text=a)
                                text3.place(x=s,y=d)
                                d+=40
                    
            mycursor.execute('select food_code from menu where food_type ="Soft Drinks"  and food_code>130 ;')
            Food_Code=mycursor.fetchall()
                        
            d=230
            s=600
            for a in Food_Code:                           
                                text4=Label(softy_screen,font=(30),text=a)
                                text4.place(x=s,y=d)
                                d+=40
            mycursor.execute('select food_name from menu where food_type ="Soft Drinks"  and food_code>130;')
            Food_Name=mycursor.fetchall()

            d=230
            s=700
            for a in Food_Name:                          
                                text5=Label(softy_screen,font=(30),text=a)
                                text5.place(x=s,y=d)
                                d+=40
            mycursor.execute('select price from menu where food_type ="Soft Drinks" and food_code>130 ;')
            Price=mycursor.fetchall()

            d=230
            s=920
            for a in Price:                     
                                text6=Label(softy_screen,font=(30),text=a)
                                text6.place(x=s,y=d)
                                d+=40

            button12=Button(softy_screen,text ="Back",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.deiconify(),softy_screen.destroy()])
                     
            button12.place(x=700,y=600) 
                                
      softies=Button(root, text = "Swizzy Drinks",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.withdraw(),softy()])
      softies.pack(pady = 50)
      softies.place(x=160,y=250)
      adj2=Label(root, text = "Sweet and Fizzy",font=(30))
      adj2.place(x=370,y=255)
      softycode=Label(root,text='121  -  140',font=(30))
      softycode.place(x=620,y=250)

      def snacks():
            
            snacks_screen=Toplevel()
            snacks_screen.title("MAGIC MEAL")
            snacks_screen.geometry("1000x667")        

            label=Label(snacks_screen,text='Snacks',font=('Gabriola',80))
            label.place(x=340,y=20)
                            
            food_code=Label(snacks_screen,text='Food Code',font=(30))
            food_code.place(x=130,y=180)
            food_name=Label(snacks_screen,text='Food Name',font=(30))
            food_name.place(x=280,y=180)
            price_name=Label(snacks_screen,text='Price(in Rs)',font=(30))
            price_name.place(x=450,y=180)

            food_code2=Label(snacks_screen,text='Food Code',font=(30))
            food_code2.place(x=580,y=180)
            food_name2=Label(snacks_screen,text='Food Name',font=(30))
            food_name2.place(x=730,y=180)
            price_name2=Label(snacks_screen,text='Price(in Rs)',font=(30))
            price_name2.place(x=890,y=180)
            mycursor.execute('select food_code from menu where food_type ="Snacks" and food_code<=150;')
            Food_Code=mycursor.fetchall()
                        
            d=230
            s=150
                            
            for a in Food_Code:                
                                text1=Label(snacks_screen,font=(30),text=a)
                                text1.place(x=s,y=d)
                                d+=40
            mycursor.execute('select food_name from menu where food_type ="Snacks"  and food_code<=150 ;')
            Food_Name=mycursor.fetchall()

            d=230
            s=250
            for a in Food_Name:                         
                                text2=Label(snacks_screen,font=(30),text=a)
                                text2.place(x=s,y=d)
                                d+=40
            mycursor.execute('select price from menu where food_type ="Snacks"  and food_code<=150 ;')
            Price=mycursor.fetchall()

            d=230
            s=470
            for a in Price:                         
                                text3=Label(snacks_screen,font=(30),text=a)
                                text3.place(x=s,y=d)
                                d+=40
               
            mycursor.execute('select food_code from menu where food_type ="Snacks"  and food_code>150 ;')
            Food_Code=mycursor.fetchall()
                        
            d=230
            s=600
            for a in Food_Code:            
                                text4=Label(snacks_screen,font=(30),text=a)
                                text4.place(x=s,y=d)
                                d+=40
            mycursor.execute('select food_name from menu where food_type ="Snacks"  and food_code>150;')
            Food_Name=mycursor.fetchall()

            d=230
            s=700
            for a in Food_Name:                              
                                text5=Label(snacks_screen,font=(30),text=a)
                                text5.place(x=s,y=d)
                                d+=40
            mycursor.execute('select price from menu where food_type ="Snacks" and food_code>150 ;')
            Price=mycursor.fetchall()

            d=230
            s=910
            for a in Price:                            
                                text6=Label(snacks_screen,font=(30),text=a)
                                text6.place(x=s,y=d)
                                d+=40

            button12=Button(snacks_screen,text ="Back",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.deiconify(),snacks_screen.destroy()])
                     
            button12.place(x=700,y=600) 
                                
      snack=Button(root, text = "Healicious Snacks",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.withdraw(),snacks()])
      snack.pack(pady = 50)
      snack.place(x=160,y=300)
      adj3=Label(root, text = "Healthy and Delicious",font=(30))
      adj3.place(x=370,y=305)
      snackscode=Label(root,text='141  -  160',font=(30))
      snackscode.place(x=620,y=300)
      
      def main_core():
            
            maincore_screen=Toplevel()
            maincore_screen.title("MAGIC MEAL")
            maincore_screen.geometry("1000x667")        

            label=Label(maincore_screen,text='Main Course',font=('Gabriola',80))
            label.place(x=320,y=20)
                            
            food_code=Label(maincore_screen,text='Food Code',font=(30))
            food_code.place(x=130,y=180)
            food_name=Label(maincore_screen,text='Food Name',font=(30))
            food_name.place(x=280,y=180)
            price_name=Label(maincore_screen,text='Price(in Rs)',font=(30))
            price_name.place(x=450,y=180)

            food_code2=Label(maincore_screen,text='Food Code',font=(30))
            food_code2.place(x=580,y=180)
            food_name2=Label(maincore_screen,text='Food Name',font=(30))
            food_name2.place(x=730,y=180)
            price_name2=Label(maincore_screen,text='Price(in Rs)',font=(30))
            price_name2.place(x=890,y=180)
            mycursor.execute('select food_code from menu where food_type ="Main Course" and food_code<=170;')
            Food_Code=mycursor.fetchall()
                        
            d=230
            s=150
                            
            for a in Food_Code:                              
                                text1=Label(maincore_screen,font=(30),text=a)
                                text1.place(x=s,y=d)
                                d+=40
            mycursor.execute('select food_name from menu where food_type ="Main Course"  and food_code<=170 ;')
            Food_Name=mycursor.fetchall()

            d=230
            s=250
            for a in Food_Name:                               
                                text2=Label(maincore_screen,font=(30),text=a)
                                text2.place(x=s,y=d)
                                d+=40
            mycursor.execute('select price from menu where food_type ="Main Course"  and food_code<=170 ;')
            Price=mycursor.fetchall()

            d=230
            s=470
            for a in Price:            
                                text3=Label(maincore_screen,font=(30),text=a)
                                text3.place(x=s,y=d)
                                d+=40
                   
            mycursor.execute('select food_code from menu where food_type ="Main Course"  and food_code>170 ;')
            Food_Code=mycursor.fetchall()
                        
            d=230
            s=600
            for a in Food_Code:                            
                                text4=Label(maincore_screen,font=(30),text=a)
                                text4.place(x=s,y=d)
                                d+=40
            mycursor.execute('select food_name from menu where food_type ="Main Course"  and food_code>170;')
            Food_Name=mycursor.fetchall()

            d=230
            s=700
            for a in Food_Name:                             
                                text5=Label(maincore_screen,font=(30),text=a)
                                text5.place(x=s,y=d)
                                d+=40
            mycursor.execute('select price from menu where food_type ="Main Course" and food_code>170 ;')
            Price=mycursor.fetchall()

            d=230
            s=910
            for a in Price:                          
                                text6=Label(maincore_screen,font=(30),text=a)
                                text6.place(x=s,y=d)
                                d+=40

            button12=Button(maincore_screen,text ="Back",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.deiconify(),maincore_screen.destroy()])
                     
            button12.place(x=700,y=600) 
                                
      main_course=Button(root, text = "Spory Main Course",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.withdraw(),main_core()])
      main_course.pack(pady = 50)
      main_course.place(x=160,y=350)
      adj4=Label(root, text = "Spicy and Savory",font=(30))
      adj4.place(x=370,y=355)
      maincode=Label(root,text='161  -  180',font=(30))
      maincode.place(x=620,y=350)

      def desserts():
            
            dessert_screen=Toplevel()
            dessert_screen.title("MAGIC MEAL")
            dessert_screen.geometry("1000x667")        

            label=Label(dessert_screen,text='Dessert',font=('Gabriola',80))
            label.place(x=370,y=20)
                            
            food_code=Label(dessert_screen,text='Food Code',font=(30))
            food_code.place(x=130,y=180)
            food_name=Label(dessert_screen,text='Food Name',font=(30))
            food_name.place(x=280,y=180)
            price_name=Label(dessert_screen,text='Price(in Rs)',font=(30))
            price_name.place(x=450,y=180)

            food_code2=Label(dessert_screen,text='Food Code',font=(30))
            food_code2.place(x=580,y=180)
            food_name2=Label(dessert_screen,text='Food Name',font=(30))
            food_name2.place(x=730,y=180)
            price_name2=Label(dessert_screen,text='Price(in Rs)',font=(30))
            price_name2.place(x=890,y=180)
            mycursor.execute('select food_code from menu where food_type ="Dessert" and food_code<=190;')
            Food_Code=mycursor.fetchall()
                        
            d=230
            s=150
                            
            for a in Food_Code:                    
                                text1=Label(dessert_screen,font=(30),text=a)
                                text1.place(x=s,y=d)
                                d+=40
            mycursor.execute('select food_name from menu where food_type ="Dessert"  and food_code<=190 ;')
            Food_Name=mycursor.fetchall()

            d=230
            s=250
            for a in Food_Name:                                 
                                text2=Label(dessert_screen,font=(30),text=a)
                                text2.place(x=s,y=d)
                                d+=40
            mycursor.execute('select price from menu where food_type ="Dessert"  and food_code<=190 ;')
            Price=mycursor.fetchall()

            d=230
            s=470
            for a in Price:                              
                                text3=Label(dessert_screen,font=(30),text=a)
                                text3.place(x=s,y=d)
                                d+=40
               
            mycursor.execute('select food_code from menu where food_type ="Dessert"  and food_code>190 ;')
            Food_Code=mycursor.fetchall()
                        
            d=230
            s=600
            for a in Food_Code:                    
                                text4=Label(dessert_screen,font=(30),text=a)
                                text4.place(x=s,y=d)
                                d+=40
            mycursor.execute('select food_name from menu where food_type ="Dessert"  and food_code>190;')
            Food_Name=mycursor.fetchall()

            d=230
            s=700
            for a in Food_Name:
                                text5=Label(dessert_screen,font=(30),text=a)
                                text5.place(x=s,y=d)
                                d+=40
            mycursor.execute('select price from menu where food_type ="Dessert" and food_code>190 ;')
            Price=mycursor.fetchall()

            d=230
            s=910
            for a in Price:
          
                                text6=Label(dessert_screen,font=(30),text=a)
                                text6.place(x=s,y=d)
                                d+=40

            button12=Button(dessert_screen,text ="Back",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.deiconify(),dessert_screen.destroy()])
                     
            button12.place(x=700,y=600) 
                                
      dessert=Button(root, text = "Fruitful Dessert",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.withdraw(),desserts()])
      dessert.pack(pady = 50)
      dessert.place(x=160,y=400)
      adj5=Label(root, text = "Fruity and Flavorful",font=(30))
      adj5.place(x=370,y=405)
      descode=Label(root,text='181  -  200',font=(30))
      descode.place(x=620,y=400)

def update():

      global label15,button12,add,remove,alter
      label15=Label(root,text='Update Menu',font=('Gabriola',60))
      label15.place(x=300,y=70)
      insert=Button(root,text = "Add a new dish",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[label15.destroy(),button12.destroy(),insert.destroy(),remove.destroy(),
      alter.destroy(),add()])
      insert.place(x=250,y=250)
      remove=Button(root,text = "Remove a dish",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[label15.destroy(),button12.destroy(),insert.destroy(),remove.destroy(),
      alter.destroy(),delete()])
      remove.place(x=250,y=325)
      alter=Button(root,text = "Make changes in menu",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[label15.destroy(),button12.destroy(),insert.destroy(),
      remove.destroy(),alter.destroy(),change()])
      alter.place(x=250,y=400)

      button12=Button(root,text ="Back",bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[label15.destroy(),button12.destroy(),insert.destroy(),remove.destroy(),
      alter.destroy(),manager()])
      button12.place(x=250,y=500)

      def add():
            global adding,food_name,food_type,food_code,price,f_name,category,f_code,prices,button13

            adding=Label(root,text='Add a new dish',font=('Gabriola',60))
            adding.place(x=300,y=70)
            food_name=Label(root,text='Enter the name of dish :', font=('Bold',15))
            food_name.place(x=220,y=240)
            food_type=Label(root,text='Category of dish', font=('Bold',15))
            food_type.place(x=220,y=290)
            food_code=Label(root,text='Food Code', font=('Bold',15))
            food_code.place(x=220,y=340)
            price=Label(root,text='Price',font=('Bold',15))
            price.place(x=220,y=390)

            f_name=Entry(root,width=15,font=('Arial',15))
            f_name.place(x=500,y=240)
            cat_opt=['Starters','Soft Drinks','Main Course','Snacks','Dessert']
            cate=StringVar()
            category=OptionMenu(root,cate,*cat_opt)
            category.place(x=520,y=290)
            category.config(width=15)
            f_code=Entry(root,width=15,font=('Arial',15))
            f_code.place(x=500,y=340)
            prices=Entry(root,width=15,font=('Arial',15))
            prices.place(x=500,y=390)

            confirm= Button(root,text='Confirm ',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[check()])
            confirm.place(x=470,y=430)
            button13=Button(root,text='Back ',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[adding.destroy(),food_name.destroy(),food_type.destroy(),food_code.destroy(),
            price.destroy(),f_name.destroy(),category.destroy(),f_code.destroy(),prices.destroy(),confirm.destroy(),button13.destroy(),update()])
            button13.place(x=250,y=490)


            def check():
                  fn=f_name.get()
                  ft=str(cate.get())
                  if (fn=='' or ft=='') or (f_code.get()=='' or prices.get()==''):
                        messagebox.showinfo("Invalid details","Insert enter all the columns!! Please enter valid food details.")
                        root.withdraw(),root.deiconify()
                  else:
                        fc=int(f_code.get())
                        pr=int(prices.get())
                        qry='select food_code from menu where food_code=%s'
                        val=[fc]
                        mycursor.execute(qry,val)
                        m=mycursor.fetchone()
                        if m==None:
                              answer= askyesno(title='Confirmation',message = 'Are you sure you want to add "%s" in the menu' %(f_name.get()))
                              if answer:
                                    qry="INSERT INTO menu(Food_Name, Food_Type, Food_Code, Price) VALUES (%s,%s,%s,%s)"
                                    val= [fn,ft,fc,pr]
                                    mycursor.execute(qry,val)
                                    con.commit()
                                    messagebox.showinfo("New Dish!!","The dish is added to the menu.Thank You!" )
                                    root.withdraw(),root.deiconify(),f_name.delete(0,END),f_code.delete(0,END),prices.delete(0,END)
                        else:
                              messagebox.showinfo("Duplicate Entries","Two food items can't have the same food code .")
                              root.withdraw(),root.deiconify()
      def delete():

            global removing,r_name,r_code,rem_fn,rem_fc,sub_fn,sub_fc,button14,vertical
            removing=Label(root,text='Remove a dish',font=('Gabriola',60))
            removing.place(x=300,y=70)
            
            r_name=Label(root,text='Enter the name of dish to be removed',font=('Bold',12))
            r_name.place(x=200,y=250)
            r_code=Label(root,text='Enter the food code of dish to be removed',font=('Bold',12))
            r_code.place(x=550,y=250)

            rem_fn=Entry(root,width=15,font=('Arial',15))
            rem_fn.place(x=240,y=320)
            rem_fc=Entry(root,width=15,font=('Arial',15))
            rem_fc.place(x=600,y=320)

            vertical=Frame(root,bg='black',height=350,width=5)
            vertical.place(x=500,y=230)

            def rem_by_fn():
                  fn=rem_fn.get()
                  if fn=='' :
                        messagebox.showinfo("Invalid details"," Please enter valid food name.")
                        root.withdraw(),root.deiconify()
                  else :
                        qry='select food_code,food_type,price from menu where food_name=%s;'
                        val=[fn]
                        mycursor.execute(qry,val)
                        rec=mycursor.fetchall()
                        if rec==[]:
                              messagebox.showinfo("No Records","The dish '%s' does not exist in the menu!! Kindly check again."%(fn))
                              root.withdraw(),root.deiconify()
                        else:
                              answer=askyesno(title='Confirmation',message = "Are you sure that you want to delete the dish '%s' ,' %s' ,'%s' ,'%s' from the menu??"%(fn,rec[0][0],rec[0][1],rec[0][2]))
                              if answer:
                                    qry="delete from menu where food_name=%s ;"
                                    val=[fn]
                                    mycursor.execute(qry,val)
                                    con.commit()
                                    messagebox.showinfo("Dish removed successfully","The dish %s has been removed from the menu."%(fn))
                                    root.withdraw(),root.deiconify(),rem_fn.delete(0,END),rem_fc.delete(0,END)
                              else:
                                    root.withdraw(),root.deiconify()

            sub_fn=Button(root,text='Submit',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[rem_by_fn()])
            sub_fn.place(x=280,y=370)
                        
            def rem_by_fc():
                  fc=rem_fc.get()
                  if fc=='' :
                        messagebox.showinfo("Invalid details"," Please enter valid food code.")
                        root.withdraw(),root.deiconify()
                  else :
                        fc=int(rem_fc.get())
                        qry='select food_name,food_type,price from menu where food_code=%s;'
                        val=[fc]
                        mycursor.execute(qry,val)
                        rec=mycursor.fetchall()
                        if rec==[]:
                              messagebox.showinfo("No Records","The dish '%s' does not exist in the menu!! Kindly check again."%(fc))
                              root.withdraw(),root.deiconify()
                        else:
                              answer=askyesno(title='Confirmation',message ="Are you sure that you want to delete the dish '%s' , '%s' ,'%s' ,'%s' from the menu??" %(rec[0][0],fc,rec[0][1],rec[0][2]))
                              if answer:
                                    qry="delete from menu where food_code=%s ;"
                                    val=[fc]
                                    mycursor.execute(qry,val)
                                    con.commit()
                                    messagebox.showinfo("Dish removed successfully","The dish %s of food code %s has been removed from the menu."%(rec[0][0],fc))
                                    root.withdraw(),root.deiconify(),rem_fn.delete(0,END),rem_fc.delete(0,END)
                              else:
                                    root.withdraw(),root.deiconify()
                                    
            sub_fc=Button(root,text='Submit',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[rem_by_fc()])
            sub_fc.place(x=650,y=370)
            button14=Button (root,text='Back',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[removing.destroy(),r_name.destroy(),r_code.destroy(),rem_fn.destroy(),
            rem_fc.destroy(),sub_fn.destroy(),sub_fc.destroy(),button14.destroy(),vertical.destroy(),update()])
            button14.place(x=250,y=490)

      def change():
            global head,label16,option_menu1,info,fc_entry,button15,button17,fc_store
            head=Label(root,text='Edit Food Info',font=('Gabriola',60))
            head.place(x=300,y=70)
            info=Label(root,text='You can change the information about the existing dishes of the menu by entering the food code of that dish.',font=('Bold',11))
            info.place(x=160,y=250)
            option1=['Food_Name','Food_Type', 'Food_Code', 'Price']
            value_inside1=StringVar()
            fc_entry=Label(root,text='Enter the food code of the dish whose information you have to change:',font=('Bold',16))
            fc_entry.place(x=195,y=300)
            fc_store=Entry(root,width=15,font=('Arial',15))
            fc_store.place(x=450,y=330)
            def code_check():
                  qry='select food_code from menu where food_code=%s;'
                  val=[fc_store.get()]
                  mycursor.execute(qry,val)
                  rec=mycursor.fetchall()
                  if rec==[]:
                        messagebox.showinfo("No Records!!","Does not exist any dish with food code as '%s' !! Kindly check again."%(fc_store.get()))
                        root.withdraw(),root.deiconify()
                  elif str(value_inside1)=='' or str(fc_store.get())=='' :
                        messagebox.showinfo("Incomplete details!!","Please fill all the columns correctly.")
                        root.withdraw(),root.deiconify()
                  else:
                        root.withdraw(),alter()
                              
            def insval1():
                  global om1
                  for a in option1:
                        if a==value_inside1.get():
                              om1=a
            label16=Label(root,text='Make changes in column whose value is to be changed :',font=('Bold',17))
            label16.place(x=230,y=390)
            option_menu1=OptionMenu(root,value_inside1,*option1)
            option_menu1.place(x=450,y=430)
            option_menu1.config(width=15)
            
            button15=Button (root,text='Back',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[head.destroy(),label16.destroy(),button17.destroy(),option_menu1.destroy(),
            info.destroy(),fc_entry.destroy(),fc_store.destroy(),button15.destroy(),update()])
            button15.place(x=250,y=490)
            

            def alter():
                  root1=Toplevel()
                  root1.title("MAGIC MEAL")
                  root1.geometry("1000x667")
                  head=Label(root1,text='Edit Food Info',font=('Gabriola',60))
                  head.place(x=300,y=70)
                  global label18,entry1,button16,om1,fc_store
                  label18=Label(root1,text='Set the new value of %s whose food code is %s :'  %(om1,fc_store.get()),font=('Bold',17))
                  label18.place(x=200,y=250)
                  code_store=fc_store.get()
                  entry1=Entry(root1,width=15,font=('Arial',20))
                  entry1.place(x=450,y=300)
                  button16=Button (root1,text='Back',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root1.destroy(),root.deiconify()])
                  button16.place(x=250,y=490)
                  def vp():
                        global lbl1,lbl2,lbl3,lbl4,lbl5,lbl6,lbl7,lbl8
                        qry='select * from menu where food_code=%s;'
                        val=[code_store]
                        mycursor.execute(qry,val)
                        m=mycursor.fetchone()
                        lbl1=Label(root1,text='Food Name',font=('Bold',14))
                        lbl1.place(x=220,y=360)
                        lbl2=Label(root1,text='Food Category',font=('Bold',14))
                        lbl2.place(x=420,y=360)
                        lbl3=Label(root1,text='Food Code',font=('Bold',14))
                        lbl3.place(x=620,y=360)
                        lbl4=Label(root1,text='Price',font=('Bold',14))
                        lbl4.place(x=820,y=360)
                        lbl5=Label(root1,text=m[0],font=('Bold',14))
                        lbl5.place(x=220,y=400)
                        lbl6=Label(root1,text=m[1],font=('Bold',14))
                        lbl6.place(x=420,y=400)
                        lbl7=Label(root1,text=m[2],font=('Bold',14))
                        lbl7.place(x=620,y=400)
                        lbl8=Label(root1,text=m[3],font=('Bold',14))
                        lbl8.place(x=820,y=400)
                        submit2=Button(root1,text='Submit',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[subm()])
                        submit2.place(x=490,y=450)
                        button23=Button (root1,text='Back',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root1.destroy(),root.deiconify()])
                        button23.place(x=250,y=490)
                  button22=Button (root1,text='View current record',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[button22.destroy(),vp()])
                  button22.place(x=250,y=380)
                  def subm():
                        a=entry1.get()
                        b=code_store
                        if a=='' :
                              messagebox.showinfo("Invalid details"," Please enter valid information.")
                              root1.destroy(),alter()
                        else:
                              qry='select food_name,food_code,food_type,price from menu where food_code=%s;'
                              val=[b]
                              mycursor.execute(qry,val)
                              rec=mycursor.fetchall()
                              if (om1=='Food_Code'):
                                    answer=askyesno(title='Confirmation',message ="Do you want to change food code of  %s from %s to %s ??"%(rec[0][0],rec[0][1],a))
                                    if answer:
                                                a=int(entry1.get())
                                                qry='select food_code from menu where food_code=%s;'
                                                val=[a]
                                                mycursor.execute(qry,val)
                                                rec=mycursor.fetchall()
                                                if rec==[]:                                                      
                                                      qry='update menu set Food_Code =%s where Food_Code=%s;'
                                                      val=[a,b]
                                                      mycursor.execute(qry,val)
                                                      con.commit()
                                                      messagebox.showinfo("Submitted successfully","You can view the changes in Menu section!!")
                                                      root1.destroy(),root.deiconify()
                                                else:
                                                      messagebox.showinfo("Duplicate Entry","Two food items can't have the same food codes.")
                                                      root1.destroy(),alter()
                              elif (om1=='Food_Name'):
                                    answer=askyesno(title='Confirmation',message ="Do you want to change food name of %s to %s ??"%(rec[0][0],a))
                                    if answer:
                                          qry='update menu set Food_Name =%s where Food_Code=%s;'
                                          val=[a,b]
                                          mycursor.execute(qry,val)
                                          con.commit()
                                          messagebox.showinfo("Submitted successfully","You can view the changes in Menu section!!")
                                          root1.destroy(),root.deiconify()
                                    else:
                                          root1.destroy(),alter()
                              elif (om1=='Food_Type'):
                                    answer=askyesno(title='Confirmation',message ="Do you want to change food type of %s from %s to %s ??"%(rec[0][0],rec[0][2],a))
                                    if answer:
                                          qry='update menu set Food_Type =%s where Food_code=%s;'
                                          val=[a,b]
                                          mycursor.execute(qry,val)
                                          con.commit()
                                          messagebox.showinfo("Submitted successfully","You can view the changes in Menu section!!")
                                          root1.destroy(),root.deiconify()
                                    else:
                                          root1.destroy(),alter()
                              elif (om1=='Price'):
                                    answer=askyesno(title='Confirmation',message ="Do you want to change price of %s from %s to %s ??"%(rec[0][0],rec[0][3],a))
                                    if answer:
                                          qry='update menu set Price =%s where Food_Code=%s;'
                                          val=[a,b]
                                          mycursor.execute(qry,val)
                                          con.commit()
                                          messagebox.showinfo("Submitted successfully","You can view the changes in Menu section!!")
                                          root1.withdraw(),root1.deiconify()
                                    else:
                                          root1.destroy(),alter()
                  submit1=Button(root1,text='Submit',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[subm()])
                  submit1.place(x=490,y=450)

            button17=Button(root,text='Next',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[insval1(),code_check()])
            button17.place(x=450,y=500)

def allcust():
      ac_screen=Toplevel()
      ac_screen.title("MAGIC MEAL")
      ac_screen.geometry("1100x667")        

      label=Label(ac_screen,text='All Customer Details',font=('Gabriola',50))
      label.place(x=280,y=20)
      sb=Scrollbar(ac_screen,orient=VERTICAL,width=30)
      sb.pack(side=RIGHT,fill=Y)
      sb.place(x=1020,y=300)
      labelu=Label(ac_screen,text='Customer ID', font=('Bold', 15))
      labelu.place(x=30,y=150)
      labelv=Label(ac_screen,text='Customer Name', font=('Bold', 15))
      labelv.place(x=200,y=150)
      labelw=Label(ac_screen,text='Table Name', font=('Bold', 15))
      labelw.place(x=440,y=150)
      labelx=Label(ac_screen,text='Phone No.', font=('Bold', 15))
      labelx.place(x=590,y=150)
      labely=Label(ac_screen,text='Visiting Date', font=('Bold', 15))
      labely.place(x=730,y=150)
      labelz=Label(ac_screen,text='Total Bill', font=('Bold', 15))
      labelz.place(x=880,y=150)
      infou=Listbox(ac_screen,height=15,width=15,font=10,yscrollcommand=sb.set)
      infou.place(x=50,y=200)
      infov=Listbox(ac_screen,height=15,width=50,font=10,yscrollcommand=sb.set)
      infov.place(x=140,y=200)
      infow=Listbox(ac_screen,height=15,width=20,font=10,yscrollcommand=sb.set)
      infow.place(x=440,y=200)
      infox=Listbox(ac_screen,height=15,width=25,font=10,yscrollcommand=sb.set)
      infox.place(x=560,y=200)
      infoy=Listbox(ac_screen,height=15,width=25,font=10,yscrollcommand=sb.set)
      infoy.place(x=710,y=200)
      infoz=Listbox(ac_screen,height=15,width=15,font=10,yscrollcommand=sb.set)
      infoz.place(x=860,y=200)
      qry='select * from customer order by visiting_date desc;'
      mycursor.execute(qry)
      cust_details=mycursor.fetchall()
      sb.config(command=lambda:[infou.yview(),infov.yview(),infow.yview(),infox.yview(),infoy.yview(),infoz.yview()])
      for a in cust_details:
            infou.insert(END,a[0])
            infov.insert(END,a[1])
            infow.insert(END,a[2])
            infox.insert(END,a[3])
            infoy.insert(END,a[4])
            infoz.insert(END,a[5])
      button24=Button (ac_screen,text='Back',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.deiconify(),ac_screen.destroy()])
      button24.place(x=150,y=600)

def billing():
      global bill_label,bill_name,bname,btable,billtable,bsub,button25
      table_ki_list=['Spice','Ramen','Olive','Crepe','Cumin','Thyme','Maple']
      table_list=['Spice','Ramen','Olive','Crepe','Cumin','Thyme','Maple']
      mycursor.execute('select distinct table_name from orders where table_name is not null;' )
      names=mycursor.fetchall()
      if names==[]:
            messagebox.showinfo('Empty table','No customers in the restaurant')
            root.withdraw(),root.deiconify()
      else:
            label6.destroy(),button10.destroy(),menu_button.destroy(),button32.destroy(),update_button.destroy(),bill_button.destroy(),prevc.destroy()
            bill_label=Label(root,text='Billing', font=('Gabriola',60))
            bill_label.place(x=370,y=50)
            bill_name=Label(root,text="Enter the customer's name to be written on the bill",font=("Arial",15))
            bill_name.place(x=230,y=230)
            bname=Entry(root,width=35,font=('Arial',20))
            bname.place(x=250,y=270)

            for c in names:
                  table_list.remove(str(c)[2: 7])
            for d in table_list:
                        table_ki_list.remove(d)
            btable=Label(root,text="Select the Table  :",font=("Arial",15))
            btable.place(x=220,y=360)
            t_name=StringVar()
            billtable=OptionMenu(root,t_name,*table_ki_list)
            billtable.place(x=500,y=360)
            billtable.config(width=15)
            bsub=Button(root,text='Generate Bill',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[bgen()])
            bsub.place(x=455,y=450)
            button25=Button(root,text='Back',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[bill_label.destroy(),bill_name.destroy(),bname.destroy(),btable.destroy(),
            billtable.destroy(),bsub.destroy(),button25.destroy(),manager()])
            button25.place(x=250,y=490)
            def bgen():
                  m=bname.get()
                  n=str(t_name.get())
                  if m=='' or n=='':
                        messagebox.showinfo("Incomplete details","Please enter valid entries to generate bill.")
                        root.withdraw(),root.deiconify()
                  else:
                        answer=askyesno(title='Confirmation',message ="Are you sure %s want to check out?"%(m))
                        if answer:
                              bname.delete(0,END),root.withdraw()
                              bill_screen=Toplevel()
                              bill_screen.title("MAGIC MEAL")
                              bill_screen.geometry("1100x667")
                              bhead=Label(bill_screen,text="MAGIC MEAL",font=('Gabriola',48))
                              bhead.place(x=390,y=0)
                              ph=Label(bill_screen,text="Tel : 9664801069, 9420561126",font=('Arial',10))
                              ph.place(x=430,y=80)
                              mail=Label(bill_screen,text="Email : pandyadevrushi0@gmail.com",font=('Arial',10))
                              mail.place(x=430,y=100)
                              horizontal=Frame(bill_screen,bg='black',height=5,width=320)
                              horizontal.place(x=127,y=133)
                              invoice=Label(bill_screen,text ="I N V O I C E",font=('Arial',15))
                              invoice.place(x=450,y=120)
                              horizontal2=Frame(bill_screen,bg='black',height=5,width=330)
                              horizontal2.place(x=575,y=133)
                              qry='select distinct custid from orders where table_name=%s'
                              val=[n]
                              mycursor.execute(qry,val)
                              recd=mycursor.fetchall()
                              p=(str(random.choice(range(10000,99999))) +str((recd[0][0])))
                              billno_label=Label(bill_screen,text="Invoice No. : ",font=("Arial",15))
                              billno_label.place(x=220,y=150)        
                              bill_no=Label(bill_screen,text="%s"%(p),font=("Arial",15))
                              bill_no.place(x=340,y=150)
                              custname=Label(bill_screen,text="Customer Name :",font=("Arial",15))
                              custname.place(x=220,y=175)
                              billname=Label(bill_screen,text="%s"%(m),font=("Arial",15))
                              billname.place(x=380,y=175)
                              qry='select distinct phone_no from customer where table_name=%s'
                              val=[n]
                              mycursor.execute(qry,val)
                              rec=mycursor.fetchall()
                              bill_tb=Label(bill_screen,text='Phone No. :',font=("Arial",15))
                              bill_tb.place(x=220,y=200)
                              bill_table=Label(bill_screen,text='%s'%(str(rec[0])[2:12]),font=("Arial",15))
                              bill_table.place(x=340,y=200)
                              
                              samay = datetime.now()
                              today_date=datetime.today()
                              date_label=Label(bill_screen,text="Date : %s"%(str(today_date)[0:10]),font=("Arial",15))
                              date_label.place(x=700,y=150)
                              tlabel=Label(bill_screen,text="Time :",font=("Arial",15))
                              tlabel.place(x=700,y=175)
                              time=Label(bill_screen,text="%s"%(str(samay)[11:19]),font=("Arial",15))
                              time.place(x=760,y=175)
                              dash =Label(bill_screen,text='--------------------------------------------------------------------------------------------------------------',font=("Arial",15))
                              dash.place(x=127,y=225)
                              items=Label(bill_screen,text='Items',font=("Arial",10))
                              items.place(x=350,y=250)
                              qty=Label(bill_screen,text='Qty',font=("Arial",10))
                              qty.place(x=580,y=250)
                              price=Label(bill_screen,text='Price',font=("Arial",10))
                              price.place(x=670,y=250)
                              value=Label(bill_screen,text='Total Amount',font=("Arial",10))
                              value.place(x=730,y=250)
                              items_list=Listbox(bill_screen,height=10,width=33,font=8)
                              items_list.place(x=200,y=270)
                              qty_list=Listbox(bill_screen,height=10,width=8,font=8)
                              qty_list.place(x=550,y=270)
                              price_list=Listbox(bill_screen,height=10,width=8,font=8)
                              price_list.place(x=640,y=270)
                              val_list=Listbox(bill_screen,height=10,width=8,font=8)
                              val_list.place(x=730,y=270)
                              qry='select dish_name,sum(qty),price,sum(total_price) from orders where custid=%s and qty is not null group by dish_name  ;'
                              val=[recd[0][0]]
                              mycursor.execute(qry,val)
                              dish_names=mycursor.fetchall()
                              tot_amt=0
                              for k in dish_names:
                                    items_list.insert(END,k[0])
                                    qty_list.insert(END,k[1])
                                    price_list.insert(END,k[2])
                                    val_list.insert(END,k[3])
                                    tot_amt+=k[3]
                              subt=Label(bill_screen,text='Subtotal',font=("Arial",15))
                              subt.place(x=200,y=520)
                              subamt=Label(bill_screen,text='Rs  %s'%(tot_amt),font=("Arial",15))
                              subamt.place(x=730,y=520)
                              subgst=Label(bill_screen,text='Subtotal including 5% GST',font=("Arial",15))
                              subgst.place(x=200,y=555)
                              subamtgst=Label(bill_screen,text='Rs  %s'%(int(tot_amt )* 1.05),font=("Arial",15))
                              subamtgst.place(x=730,y=555)
                              qry='update customer set name=%s where table_name=%s and custid=%s'
                              val=[m,n,int(recd[0][0])]
                              mycursor.execute(qry,val)
                              con.commit()
                              qry='update customer set total_bill=%s where table_name=%s and custid=%s'
                              val=[int(tot_amt)*1.05,n,int(recd[0][0])]
                              mycursor.execute(qry,val)
                              con.commit()
                              qry='update orders set table_name =null where table_name=%s and custid=%s'
                              val=[n,int(recd[0][0])]
                              mycursor.execute(qry,val)
                              con.commit()
                              qry='delete from orders where dish_name is null and custid=%s'
                              val=[int(recd[0][0])]
                              mycursor.execute(qry,val)
                              con.commit()
                              thank=Label(bill_screen,text='Thanks for Visiting!!',font=("Arial",15))
                              thank.place(x=450,y=600)
                              prt=Button (bill_screen,text='Print Bill',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[messagebox.showinfo('Service Unavailable',"Printer is not connected. Please check the printer's connection and try again.")])                       
                              prt.place(x=750,y=600)
                              button26=Button (bill_screen,text='Back',bg='#273b7a',fg='white', font=('Bold',15),command=lambda:[root.deiconify(),bill_screen.destroy(),bill_label.destroy(),bill_name.destroy(),bname.destroy(),btable.destroy(),
                              billtable.destroy(),bsub.destroy(),button25.destroy(),manager()])
                              button26.place(x=150,y=600)
                        
button1 =Button(root, text="ENTER",bg="#273b7a",fg='white', font=('Bold', 15),command=main_menu)
button1.place(x=650,y=500)
root.mainloop()
