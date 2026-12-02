import flet as ft

from exam14050730 import Store
from user_interface_flat import initialize_ui

db=Store()

def main(page:ft.Page):
    my_ui = initialize_ui(page) # تابع رو صدا می‌زنیم و آبجکت UI رو می‌گیریم
    my_ui.set_products_handler(db.get_products)
    get_user_id = db.user_id()
    my_ui.set_profit_handler(db.calculate_profit)
    reports = db.get_reports()
    # ------------------------
    # برای جدول اولین صفحه 
    reportts = db.get_factor()
    my_ui.report_view(reportts)
    # --------------------------
    users = db.show_user()
    finalReports = db.first_get_factor()

    

    def handle_add_click(e):
        name, Qty, buyingprice, sellingprice, date= my_ui.get_inputs()
        
        if not name or not Qty or not buyingprice or not sellingprice or not date:
            my_ui.set_message("لطفاً همه فیلدها رو پر کن!",ft.Colors.RED)
        else:
            try:
                db.add_product(name, Qty, buyingprice , sellingprice, date)
                # چون به طور پیش فرش یاداوری وضعیتش صفر یا اضافه نشده است 
                my_ui.set_message("یادآوری با موفقیت ذخیره شد ",ft.Colors.GREEN)
                my_ui.clear_inputs() # پاک کردن فیلدها
            except Exception as err:
                my_ui.set_message(f"خطایی رخ داد {err}",ft.Colors.RED)
        
        page.update() # آپدیت صفحه

    my_ui.set_add_button_handler(handle_add_click)
    # یعنی وقتی دکمه ی اضافه کردن کلیک شد تابع داخل پرانتز را اجرا کن
    # که یعنی برو و اطلاعات را داخل دیتا بیس ذخیره کن 

    page.update() # آپدیت نهایی صفحه
    
    def handle_open_factor_click(e):
        my_ui.show_add_factor_dialog(finalReports)
    my_ui.set_add_factor_button_handler(handle_open_factor_click)
    
    
    page.update()
    
    
    def handle_add_factor( product_id, qty, buyingprice, sellingprice, date, profit_products):
        print("تابع اجرا شد 2")
        user_id = db.user_id()
        
        if not user_id or not product_id or not qty or not buyingprice or not sellingprice or not date or not profit_products:
            my_ui.set_message("لطفاً همه فیلدها رو پر کن!", ft.Colors.RED)
        else:
            try:
                products = db.get_products()
                name = ""

                for product in products:
                    if str(product["id"]) == str(product_id):
                        name = product["name"]
                        break
                    
                db.add_factor(
                    user_id ,
                    product_id,
                    name,
                    qty,
                    buyingprice,
                    sellingprice,
                    date,
                    profit_products
                )

                my_ui.set_message("فاکتور با موفقیت ذخیره شد!", ft.Colors.GREEN)

            except Exception as err:
                my_ui.set_message(f"خطا: {err}", ft.Colors.RED)
            
            reportts = db.get_factor()
            my_ui.refresh_reminders(reportts)

        page.update()

    my_ui.set_add_factor_handler(handle_add_factor)
    
    def handle_open_user_click(e):
        my_ui.show_add_user_dialog()
        print("تابع داخل فیل واسطه اجرا شد ")
    my_ui.set_add_user_button_handler(handle_open_user_click)
    
    
    page.update()

    def handle_add_user(name, last_name , phone ):
        print("این تابع اجرا شد ")
        
        if not name or not last_name or not phone:
            my_ui.set_message("لطفاً همه فیلدها رو پر کن!",ft.Colors.RED)
        else:
            try:
                db.add_user(name, last_name, phone)
                # چون به طور پیش فرش یاداوری وضعیتش صفر یا اضافه نشده است 
                my_ui.set_message("یادآوری با موفقیت ذخیره شد ",ft.Colors.GREEN)
                my_ui.clear_inputs() # پاک کردن فیلدها
            except Exception as e:
                print(e)
        page.update() # آپدیت صفحه
            
    
    my_ui.set_add_user_handler(handle_add_user)
    # یعنی وقتی دکمه ی اضافه کردن کلیک شد تابع داخل پرانتز را اجرا کن
    # که یعنی برو و اطلاعات را داخل دیتا بیس ذخیره کن 

    page.update() # آپدیت نهایی صفحه
    
    def handle_open_reports_click(e):
        reports = db.get_reports()
        my_ui.show_report_dialog(reports)
        
    my_ui.set_show_report_button_handler(handle_open_reports_click)
    page.update() # آپدیت نهایی صفحه
    
    def handle_open_users_click(e):
        users = db.show_user()
        my_ui.show_user_dialog(users)
        
    my_ui.set_show_user_button_handler(handle_open_users_click)
    
    def handle_factor_view(user_id):
        print("ejra shod")
        factor_views = db.search_factor(user_id)
        my_ui.show_factor_view_dialog(factor_views)
        # یعنی اولین چیزی که با این ایدی پیدا کردی را داخل فیلد ها نمایش بده 
    my_ui.set_factor_veiw_handler(handle_factor_view)
    
    
    def handle_final_factor(id , status):
        db.add_final_factor(id)
        db.final_qty()
        finalReports=db.first_get_factor()
        my_ui.show_factors_final_dialog(finalReports)

    my_ui.set_final_factor_button_handler(handle_final_factor)
    # این خط تابع ثبت نهایی را به رابط کاربری میدهد 
    
    def handle_delete(id , status):
        if status=="0":
            db.delete(id)
        else:
            db.restore(id)
        page.update()
        
    factor_views = db.get_factor()
    my_ui.report_view(factor_views)
     
    my_ui.set_delete_handler(handle_delete)  
    
    page.update() 
    
    
    def handle_delete_forever(id):
       db.delete_forever(id)
    my_ui.set_delete_forever_handler(handle_delete_forever) 
    page.update()
    
        
    
        
    
    # def handle_show_reports():
    #     reports = db.get_reports()
    #     print("اره میشهه")
    #     my_ui.refresh_reminders(reports)
    #     page.update() # آپدیت صفحه
    # my_ui.set_show_report_handler(handle_show_reports)
    # page.update() # آپدیت نهایی صفحه
    
    
        
if __name__ == "__main__":
    ft.run(main)
# مشکل جدید چرا در رابط کاربری اپدیت صورت نمی گیرد ؟؟؟؟؟؟؟؟؟؟