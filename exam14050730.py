import sqlite3

class Store:
    def __init__(self):
        self.connection = sqlite3.connect("exam.db")
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()
        
    def user(self):
        self.connection = sqlite3.connect("exam.db")
        self.cursor = self.connection.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            last_name TEXT,
            phone TEXT
        )
        """)
        self.connection.commit()

    def product(self):
        self.connection = sqlite3.connect("exam.db")
        self.cursor = self.connection.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS product (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            Qty INTEGER,
            buyingprice INTEGER,
            sellingprice INTEGER,
            date TEXT
        )
        """)
        self.connection.commit()

    def firstFactor(self):
        self.connection = sqlite3.connect("exam.db")
        self.cursor = self.connection.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS firstFactor (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pname TEXT,
            product_id INTEGER,
            user_id INTEGER,
            pQty INTEGER,
            pbuyingprice INTEGER,
            psellingprice INTEGER,
            Profit INTEGER,
            pdate TEXT,
            is_add TEXT DEFAULT '0' ,
            FOREIGN KEY (product_id) REFERENCES product(id),
            FOREIGN KEY (user_id) REFERENCES user(id)
        )
        """)
        self.connection.commit()
    
    def finalFactor(self):
        self.connection = sqlite3.connect("exam.db")
        self.cursor = self.connection.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS finalFactor (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pname TEXT,
            product_id INTEGER,
            user_id INTEGER,
            pQty INTEGER,
            pbuyingprice INTEGER,
            psellingprice INTEGER,
            Profit INTEGER,
            pdate TEXT,
            is_add TEXT DEFAULT '0',
            is_delete TEXT DEFAULT '0',
            FOREIGN KEY (product_id) REFERENCES product(id),
            FOREIGN KEY (user_id) REFERENCES user(id)
        )
        """)
        self.connection.commit()
        
    # 1 means that deleted
    # 0 means that not deleted   
    def delete(self, id):
        try:
            self.cursor.execute("""
            UPDATE finalFactor SET is_delete="1" WHERE id=?                    
            """ , (id,) )
            self.connection.commit()
            print("فاکتور با موفقیت حذف شد ")  
        except Exception as e:
            print(e)
        
    def restore(self, id):
        try:
            self.cursor.execute("""
            UPDATE finalFactor SET is_delete="0" WHERE id=?                    
            """ , (id,) )
            self.connection.commit()
            print("فاکتور با موفقیت برگردانده شد ")  
        except Exception as e:
            print(e)
            
            
    def delete_forever( self , id):
        try:
            self.cursor.execute("""
            DELETE FROM finalFactor WHERE id=?                    
            """ , (id,) )
            self.connection.commit()
            print("فاکتور مورد نظر برای همیشه حذف شد ")  
        except Exception as e:
            print(e)
        
    # def not_show_delete(self):
    #     try:
    #         self.cursor.execute("""
    #         SELECT * FROM finalFactor WHERE is_delete=0                 
    #         """ )
    #         result = self.connection.commit()
    #         print("فاکتور به غیر از مواردی که حذف شده اند همگی نوشته شده اند ")  
            
    #         return result
    #     except Exception as e:
    #         print(e)
    #         return[]

    def add_product(self ,name, Qty, buyingprice, sellingprice , date):
        try:
            self.cursor.execute("""
            INSERT INTO product(name, Qty, buyingprice, sellingprice, date)
            VALUES (?, ?, ?, ? , ?)
            """, (name, Qty, buyingprice, sellingprice , date))
        # برای متن یعنی برو از اول تا اخر اون متن را داخل دیتابیس ذخیره کن 
            self.connection.commit()

            print("محصول  با موفقیت ثبت شد")
        except Exception as e:
            print(e)
    
    def add_factor(self ,user_id , product_id, pname, pQty, pbuyingprice, psellingprice, pdate , Profit ):
        self.cursor.execute("""
        INSERT INTO firstFactor(user_id,product_id, pname, pQty, pbuyingprice, psellingprice, pdate , Profit)
        VALUES (?, ?, ?, ? , ? , ? ,? , ? )
        """, (user_id,product_id, pname, pQty, pbuyingprice, psellingprice, pdate , Profit ))
        
    # برای متن یعنی برو از اول تا اخر اون متن را داخل دیتابیس ذخیره کن 
        self.connection.commit()

        print("فاکتور  با موفقیت ثبت شد")
        
        
    def add_final_factor(self , id ):
        print("تابع فاکتور نهایی ایجاد شد ") 
        self.cursor.execute("""
        INSERT INTO finalFactor(user_id,product_id, pname, pQty, pbuyingprice, psellingprice, pdate , Profit ,is_delete)
        SELECT user_id,product_id, pname, pQty, pbuyingprice, psellingprice, pdate , Profit , 0 FROM firstFActor WHERE id=?
        """ , (id,))        
    # برای متن یعنی برو از اول تا اخر اون متن را داخل دیتابیس ذخیره کن 
        
        self.cursor.execute("""
            UPDATE firstFactor SET is_add="1" WHERE id=?
        """ , (id,) )
        
        self.connection.commit()

        print("فاکتور نهاایییییییی با موفقیت ثبت شد")
        print("قسمت ایز اد با موفقیت تغییر کرد ")
         
    def final_qty(self):
        self.cursor.execute("""
            UPDATE product
            SET Qty = Qty - (
                SELECT pQty
                FROM finalFactor
                WHERE finalFactor.product_id = product.id
            )
            WHERE id IN (
                SELECT product_id
                FROM finalFactor
            )
        """)
        # قسمت ور دوم کوری بالا میگه فقط قسمت هایی را تغییر بده تعدادشون کههه ایدی هاشون اونجا باشد 
        # Thats not possible in sqLite, assuming you have a variable number of values in your IN statement. Instead, you can just clip together the query as a string with other program logic and then execute it like you would any hardcoded one
        # باعث میشه یه کوری داخل کوری دیگه اجرا بشه 
        self.connection.commit()
        print("موجودی محصولات با موفقیت کاهش یافت")
            
    def add_user(self , name , last_name , phone):
        self.cursor.execute("""
        INSERT INTO user(name, last_name, phone  )
        VALUES (?, ?, ?)
        """, (name, last_name, phone ))
    # برای متن یعنی برو از اول تا اخر اون متن را داخل دیتابیس ذخیره کن 
        self.connection.commit()

        print("کاربر  با موفقیت ثبت شد")

    def get_products(self):
        self.cursor.execute("SELECT * FROM product")
        return self.cursor.fetchall()
    
    def get_users(self):
        self.cursor.execute("SELECT * FROM user")
        return self.cursor.fetchall()
    
    def calculate_profit(self,buyingprice , sellingprice):
        profit =( sellingprice - buyingprice )
        return profit
    
    def get_reports(self):
        print("به تابع نمایش گزارش رسید")
        self.cursor.execute("""
            SELECT user.name ,
            user.last_name ,
            user.phone ,
            finalFactor.Profit ,
            finalFactor.id , 
            factor_price.total
            FROM finalFactor
            INNER JOIN user
            ON finalFactor.user_id = user.id
            INNER JOIN product
            ON finalFactor.product_id = product.id
            INNER JOIN (
                SELECT id , sum(pQty*psellingprice) AS total
                from finalFactor 
                GROUP BY id  
            )AS factor_price
                ON finalFactor.id = factor_price.id
        """ )
        
        results = self.cursor.fetchall()
        print("لیست را درست کرد")
        for row in results:
            print("امده داخل حلقه")
            print(f"نام : {row[0]} , نام خانوداگی  :{row[1]} , شماره تلفن : {row[2]} , شماره قاکتور : {row[3]} , مبلغ فاکتور : {row[4]}")
        print("از حاقه بیرون امد ")
        return results
        
    def user_id(self):
        self.cursor.execute("SELECT id FROM user LIMIT 1")
        # محدود کردن به یک یوزر
        ids = self.cursor.fetchone()
        return ids[0] if ids else None

    # جدول اولین صفحه
    def get_factor(self):
        self.cursor.execute("SELECT * FROM finalFactor")
        return self.cursor.fetchall()
    
    def first_get_factor(self):
        self.cursor.execute("SELECT * FROM firstFactor")
        return self.cursor.fetchall()
    
    def show_user(self):
        self.cursor.execute("SELECT * FROM user")
        return self.cursor.fetchall()
        
    def search_factor(self , user_id):
        self.cursor.execute("SELECT * FROM finalFactor WHERE user_id = ?" , (user_id ,))
        return self.cursor.fetchall()
        
        
myShop = Store()  
myShop.product()
myShop.firstFactor() 
myShop.finalFactor()  
myShop.user()   
myShop.get_reports()
myShop.user_id()

