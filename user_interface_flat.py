import flet as ft


class UserInterface:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "آزمون 30/7"
        self.page.rtl = True
        self.page.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        # تعریف ویجت‌ها و نسبت دادن به self
        self.text=ft.Text("آزمون ", size=30, weight="bold", color="#007bff")
        self.input_name = ft.TextField(label="نام محصول", width=300, text_align=ft.TextAlign.RIGHT)
        self.input_qty = ft.TextField(label="تعداد", width=300, text_align=ft.TextAlign.RIGHT)
        self.input_buyingprice = ft.TextField(label="قیمت خرید ", width=300, text_align=ft.TextAlign.RIGHT)
        self.input_sellingprice = ft.TextField(label="قیمت فروش", width=300, text_align=ft.TextAlign.RIGHT)
        self.input_date = ft.TextField(label="تاریخ", width=300, text_align=ft.TextAlign.RIGHT)
        
        self.message_label = ft.Text(value="", size=14)
        self.add_button = ft.ElevatedButton("اضافه کردن محصول ")
        self.add_factor_button = ft.ElevatedButton("اضافه کردن فاکتور محصولات")
        self.add_factor_handler = None
        print("رفت برای اجرای دکمه ")
        self.add_user_button = ft.ElevatedButton("اضافه کردن کابران ")
        self.add_user_handler = None
        print("دکمه اجرا شد ")
        self.show_selling_report = ft.ElevatedButton("مشاهده گزارش فروش ")
        self.show_selling_report_handler=None
        self.show_users = ft.ElevatedButton("مشاهده کاربران")
        self.show_users_handler = None
        self.factor_view_click = None   
        self.final_factor_handler = None
        self.add_final_factor_handler = None
        self.delete_handler = None
        self.delete_forever_handler = None
        
        
        # هندلر کلا مشخص میکنه با چه رویدادی مثل دکمه متن یا ... چه تابعی اجرا شود 
        # In general handlers are functions that 'handle' certain events that they are registered for
        
        
        self.reminders_view = ft.Column()
        self.reports_view = ft.DataTable(
        columns=[
                ft.DataColumn(label=ft.Text("شماره فاکتور")),
                ft.DataColumn(label=ft.Text("نام فاکتور")),
                ft.DataColumn(label=ft.Text("شماره محصول")),
                ft.DataColumn(label=ft.Text("شمار کاربر")),
                ft.DataColumn(label=ft.Text("تعداد")),
                ft.DataColumn(label=ft.Text("قیمت فروش ")),
                ft.DataColumn(label=ft.Text("قیمت خرید ")),
                ft.DataColumn(label=ft.Text("سود")),
                ft.DataColumn(label=ft.Text("تاریخ")),
                ft.DataColumn(ft.Text("عملیات"))
            ],
            rows=[]
        )
        
        
        # چیدن اجزا در صفحه
        self.page.add(
            ft.Column(
                [
                    self.text,
                    
                    self.input_name,

                    self.input_qty,

                    self.input_buyingprice,

                    self.input_sellingprice,
                    
                    self.input_date,

                    self.add_button,
                    
                    self.add_factor_button,  
                    
                    self.add_user_button,
                    
                    self.show_selling_report,
                    
                    self.show_users,
                    
                    self.reports_view            
                        
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=15 ,
                # بین تمامی اعضا یه 15 پیکسلی فاصله باشد 
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        )
        
    def report_view(self , reportts ):
        print(reportts)
        for reportt in reportts:
            row= ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(reportt[0]))),
                        ft.DataCell(ft.Text(str(reportt[1]))),
                        ft.DataCell(ft.Text(str(reportt[2]))),
                        ft.DataCell(ft.Text(str(reportt[3]))),
                        ft.DataCell(ft.Text(str(reportt[4]))),
                        ft.DataCell(ft.Text(str(reportt[5]))),
                        ft.DataCell(ft.Text(str(reportt[6]))),
                        ft.DataCell(ft.Text(str(reportt[7]))),
                        ft.DataCell(ft.Text(str(reportt[8]))),
                        ft.DataCell(
                        ft.Row(
                            [
                            ft.IconButton(
                                icon=ft.Icons.DELETE if reportt[10]=="0" else ft.Icons.RESTORE ,
                                tooltip="حذف" if reportt=="0" else "ریستور", 
                                on_click=lambda e , reminder_id=reportt[0] , status= reportt[10]: 
                                    self.delete_click(reminder_id  , status)),
                            
                            ft.IconButton(
                               icon=ft.Icons.DELETE_FOREVER , tooltip="حذف دائم",
                               on_click= lambda e , reminder_id=reportt[0]:
                                   self.confirm_delete(reminder_id)
                            )
                    
                            ]))
                        ] , 
                    )
            self.reports_view.rows.append(row) 
     
    # for deleting       
    def delete_click(self, id , status ):
        self.delete_handler(id , status)
  
    def set_delete_handler(self, handler):
        self.delete_handler = handler
        
    def confirm_delete(self , id):
        report_content = ft.Text("آیا از حذف دائمی آن اطمینان دارید ؟")
        
        dialog = ft.AlertDialog(
            title_padding=ft.Padding.all(50),
            title=ft.Text("تایید حذف "),
                content=ft.Column(
                [
                    report_content
                ],
                tight=True,
                scroll=ft.ScrollMode.AUTO,
            ),  
            
            actions=[
                ft.TextButton(
                    "بله",
                    on_click= lambda e : self.delete_forever(id)
                ),
                ft.TextButton(
                    "خیر",
                    on_click=lambda e: self.page.pop_dialog()
                ),
            ],   
        )
    
        self.page.show_dialog(dialog)
        
    def delete_forever(self , id):
        self.delete_forever_handler(id)
    
    def set_delete_forever_handler(self, handler):
        self.delete_forever_handler = handler
            
    def refresh_reminders(self, reportts):
        # همه ی اطلاعات قبلی که اضافه شده بودند را پاک کن و اطلاعات جدید را وارد کن 
        self.reports_view.rows.clear()
        self.report_view(reportts)
            

    def get_inputs(self):
        return self.input_name.value, self.input_qty.value, self.input_buyingprice.value, self.input_sellingprice.value, self.input_date.value
        # مقادیری که توسط کاربر وارد شده را میگیرد
    def clear_inputs(self):
        self.input_name.value = ""
        self.input_qty.value = ""
        self.input_buyingprice.value = ""
        self.input_sellingprice.value = ""
        self.input_date.value = ""
            
    def set_message(self, message, color):
        self.message_label.value = message
        self.message_label.color = color
        # این در فایل دوم کاردبردش مشخص میشه برای نمایش متن و رنگ پیام ها 
        
    def set_add_button_handler(self, handler):
        # این قسمت مهمه چووونننن تابعی که توسط دکمه اجرا میشود اینجاست 
        self.add_button.on_click = handler
        # واین میگه وقتی دکمه کلیک شد باید یه چی که به جاش من کلمه ی handler گذاشتمو اجرا کنی
   
    def show_add_factor_dialog(self , finalReports):
        result_view = ft.Column()

        # دریافت محصولات از دیتابیس
        products = self.get_products()
        
        def on_change(e):
            selected_id = e.control.value
            for product in products:
                if selected_id == str(product["id"]):
                    self.product_buying_price.value = str(product["buyingprice"])
                    self.product_selling_price.value = str(product["sellingprice"])
                    self.profit_products.value = str(self.calculate_profit(
                        product["buyingprice"],
                        product["sellingprice"]
                    )
                        
                    )
                    
            self.page.update()
                       
        
        # منوی کشویی انتخاب محصول
        self.product_name = ft.Dropdown(
            label="انتخاب محصول",
            width=300,
            on_select=on_change,
            options=[
                ft.dropdown.Option(
                    key=str(product["id"]),
                    text=product["name"]
                )
                for product in products
            ],
        )
        
        # فیلد قیمت خرید
        self.product_buying_price =ft.TextField(
            label="قیمت خرید",
            width=300,
            read_only=True,
            )
        

        # فیلد قیمت فروش
        self.product_selling_price = ft.TextField(
            label="قیمت فروش ",
            width=300,
            read_only=True,
        )
        
        self.qty = ft.TextField(
            label="تعداد",
            width=300,
            text_align=ft.TextAlign.RIGHT,
        )
        
        self.date = ft.TextField(
            label="تاریخ",
            width=300,
            text_align=ft.TextAlign.RIGHT,
        )
        
        
        self.profit_products = ft.TextField(
            label="سود",
            width=300,
        )
        
               
        # ساخت پنجره فاکتور
        dialog = ft.AlertDialog(
            title=ft.Text("اضافه کردن فاکتور فروش"),
            content=ft.Column(
                [
                    self.product_name,
                    self.product_buying_price,
                    self.product_selling_price,
                    self.qty,
                    self.date,
                    self.profit_products,
                    result_view,
                ],
                tight=True,
                scroll=ft.ScrollMode.AUTO,
            ),
            actions=[
                ft.TextButton(
                    "مشاهده برای ثبت نهایی",
                    on_click=lambda e: self.show_factors_final_dialog(finalReports)
                ),
                ft.TextButton(
                    "اضافه کردن اولیه",
                    on_click=self.go_add
                ),
            ],
        )

        self.page.show_dialog(dialog)
    
    def get_factor_inputs(self):
        return (self.product_name.value,
                self.qty.value,
                self.product_buying_price.value,
                self.product_selling_price.value,
                self.date.value,
                self.profit_products.value,
                )
        
    def set_add_factor_handler(self, handler):
        self.add_factor_handler = handler
        
    def go_add(self,e): 
        self.add_factor_handler(
            self.product_name.value,  # شناسه محصول
            self.qty.value,
            self.product_buying_price.value,
            self.product_selling_price.value,
            self.date.value,
            self.profit_products.value
        )
        print("mamd be go add")
   
    def set_add_factor_handler(self, handler):
        self.add_factor_handler = handler

    def set_add_factor_button_handler(self, handler):
        self.add_factor_button.on_click = handler
            
    def set_products_handler(self, handler):
        self.get_products = handler
        
        
    def set_profit_handler(self, handler):
        self.calculate_profit = handler
        

    def show_add_user_dialog(self):
        result_view = ft.Column()
        
        self.name = ft.TextField(
            label="نام ",
            width=300,
            text_align=ft.TextAlign.RIGHT,
        )
        
        self.last_name = ft.TextField(
            label="نام خانوادگی",
            width=300,
            text_align=ft.TextAlign.RIGHT,
        )
        
        self.phone = ft.TextField(
            label="شماره تلفن ",
            width=300,
            text_align=ft.TextAlign.RIGHT,
        )
        
        dialog = ft.AlertDialog(
            title=ft.Text("اضافه کردن کاربر"),
             content=ft.Column(
                [
                    self.name,
                    self.last_name,
                    self.phone,
                    result_view,
                ],
                tight=True,
                scroll=ft.ScrollMode.AUTO,
            ),
            actions=[
                ft.TextButton(
                    "اضافه کردن کاربر",
                    on_click=self.go_add_user
                ),
            ],
                    
        )
        
        self.page.show_dialog(dialog)
        
    def get_user_inputs(self):
        return (self.name.value,
                self.last_name.value,
                self.phone.value,
                )
        
    def set_add_user_handler(self, handler):
        self.add_user_handler = handler
        print("هندلر تبدیل شد به هندلر و از حالت نان بیرون امد ") 
        
    def go_add_user(self , e):
        self.add_user_handler(
            self.name.value , 
            self.last_name.value,
            self.phone.value
        )
        print("تا اینجا go add امد ")

    def set_add_user_button_handler(self, handler):
        self.add_user_button.on_click = handler
        print("دکمه کلیک شد ")
        
    def show_report_dialog(self , reports):
        print("رفت برای اجرا الالال")
        
        report_content = ft.DataTable(
            expand=True,
            columns=[
                ft.DataColumn(label=ft.Text("نام ")),
                ft.DataColumn(label=ft.Text("نام خانوادگی")),
                ft.DataColumn(label=ft.Text("شماره تلفن")),
                ft.DataColumn(label=ft.Text("سود ")),
                ft.DataColumn(label=ft.Text("شماره فاکتور ")),
                ft.DataColumn(label=ft.Text("قیمت فاکتور")),   
            ] ,
            rows=[
                ft.DataRow(
                    cells=[
                    ft.DataCell(ft.Text(str(report[0]))), 
                    ft.DataCell(ft.Text(str(report[1]))), 
                    ft.DataCell(ft.Text(str(report[2]))), 
                    ft.DataCell(ft.Text(str(report[3]))), 
                    ft.DataCell(ft.Text(str(report[4]))), 
                    ft.DataCell(ft.Text(str(report[5]))), 
                    ]
                )
                for report in reports
            ],
        )
        
        dialog = ft.AlertDialog(
            title_padding=ft.Padding.all(50),
            title=ft.Text("نمایش گزارش فاکتور"),
                content=ft.Column(
                [
                    report_content
                ],
                tight=True,
                scroll=ft.ScrollMode.AUTO,
            ),     
        )
        
        self.page.show_dialog(dialog)
             
    def set_show_report_button_handler(self , handler):
        self.show_selling_report.on_click = handler
        self.show_selling_report_handler = handler
        print("تابع هندلر جددددیییید اجرا شد ")
        
    def show_user_dialog(self , users):
        print("رفت برای اجرا الالال نمایش کاربران")
                
        report_content = ft.DataTable(
            expand=True,
            columns=[
                ft.DataColumn(label=ft.Text("شماره کاربر")),
                ft.DataColumn(label=ft.Text("نام ")),
                ft.DataColumn(label=ft.Text("نام خانوادگی")),
                ft.DataColumn(label=ft.Text("شماره تفلن")),  
                ft.DataColumn(label=ft.Text("مشاهده فاکتور")),  
            ] ,
            rows=[
                ft.DataRow(
                    cells=[
                    ft.DataCell(ft.Text(str(user[0]))), 
                    ft.DataCell(ft.Text(str(user[1]))), 
                    ft.DataCell(ft.Text(str(user[2]))), 
                    ft.DataCell(ft.Text(str(user[3]))), 
                    ft.DataCell(
                    ft.Row(
                        [ft.IconButton(ft.Icons.ASSIGNMENT_SHARP,tooltip="مشاهده فاکتور" , on_click=lambda e, user_id=user[0]: self.factor_view(user_id)),
                        ]))
                    ]
                )
                for user in users
            ],
        )
        
        dialog = ft.AlertDialog(
            title_padding=ft.Padding.all(50),
            title=ft.Text("نمایش گزارش فاکتور"),
                content=ft.Column(
                [
                    report_content
                ],
                tight=True,
                scroll=ft.ScrollMode.AUTO,
            ),     
        )
        
        self.page.show_dialog(dialog)
                
    def set_show_user_button_handler(self , handler):
        self.show_users.on_click = handler
        self.show_users_handler = handler
        print("تابع هندلر جددددیییید اجرا شد ")
        
    def factor_view(self , user_id):
        self.factor_view_click(user_id)
        
    def set_factor_veiw_handler(self , handler):
        self.factor_view_click = handler
    
    def show_factor_view_dialog(self , factor_views):
        factor_view_content = ft.DataTable(
            expand=True,
            columns=[
                ft.DataColumn(label=ft.Text("شماره فاکتور ")),
                ft.DataColumn(label=ft.Text("نام فاکتور")),
                ft.DataColumn(label=ft.Text("شماره محصول")),
                ft.DataColumn(label=ft.Text("شماره کاربر")),
                ft.DataColumn(label=ft.Text("تعداد")), 
                ft.DataColumn(label=ft.Text("قیمت فروش فاکتور")), 
                ft.DataColumn(label=ft.Text("قیمت خرید فاکتور")), 
                ft.DataColumn(label=ft.Text("سود ")),  
                ft.DataColumn(label=ft.Text("تاریخ")),
            ] ,
            rows=[
                ft.DataRow(
                    cells=[
                    ft.DataCell(ft.Text(str(view[0]))), 
                    ft.DataCell(ft.Text(str(view[1]))), 
                    ft.DataCell(ft.Text(str(view[2]))), 
                    ft.DataCell(ft.Text(str(view[3]))), 
                    ft.DataCell(ft.Text(str(view[4]))), 
                    ft.DataCell(ft.Text(str(view[5]))),
                    ft.DataCell(ft.Text(str(view[6]))), 
                    ft.DataCell(ft.Text(str(view[7]))), 
                    ft.DataCell(ft.Text(str(view[8]))), 
                    ]
                )
                for view in factor_views
            ],
        )
        
        dialog = ft.AlertDialog(
            title_padding=ft.Padding.all(50),
            title=ft.Text("نمایش گزارش فاکتور"),
                content=ft.Column(
                [
                    factor_view_content
                ],
                tight=True,
                scroll=ft.ScrollMode.AUTO,
            ),     
        )
        
        self.page.show_dialog(dialog)
        
        
    def show_factors_final_dialog(self , finalReports ):     
        
        report_content = ft.DataTable(
            expand=True,
            columns=[
                ft.DataColumn(label=ft.Text("شماره فاکتور ")),
                ft.DataColumn(label=ft.Text("نام فاکتور")),
                ft.DataColumn(label=ft.Text("شماره محصول")),
                ft.DataColumn(label=ft.Text("شماره کاربر")),
                ft.DataColumn(label=ft.Text("تعداد")), 
                ft.DataColumn(label=ft.Text("قیمت فروش فاکتور")), 
                ft.DataColumn(label=ft.Text("قیمت خرید فاکتور")), 
                ft.DataColumn(label=ft.Text("سود ")),  
                ft.DataColumn(label=ft.Text("تاریخ")),
                ft.DataColumn(label=ft.Text("عملیات")),
                
            ] ,
            rows=[
                ft.DataRow(
                    cells=[
                    ft.DataCell(ft.Text(str(re[0]))), 
                    ft.DataCell(ft.Text(str(re[1]))), 
                    ft.DataCell(ft.Text(str(re[2]))), 
                    ft.DataCell(ft.Text(str(re[3]))), 
                    ft.DataCell(ft.Text(str(re[4]))), 
                    ft.DataCell(ft.Text(str(re[5]))),
                    ft.DataCell(ft.Text(str(re[6]))), 
                    ft.DataCell(ft.Text(str(re[7]))), 
                    ft.DataCell(ft.Text(str(re[8]))), 
                    ft.DataCell(
                    ft.Row(
                        [
                        ft.IconButton(
                            icon=ft.Icons.ADD if re[9]=="0" else ft.Icons.SPELLCHECK ,
                            tooltip="اضافه نشده به فاکتور نهایی" if re=="0" else "اضافه شده به فاکتور نهایی", 
                            on_click=lambda e , reminder_id=re[0] , status= re[9]: 
                                self.final_add_click(reminder_id  , status)),
                
                        ]))
                    ]
                )
                for re in finalReports
            ],
        )
        
        dialog = ft.AlertDialog(
            title_padding=ft.Padding.all(50),
            title=ft.Text("نمایش  برای ثبت نهایی"),
                content=ft.Column(
                [
                    report_content
                ],
                tight=True,
                scroll=ft.ScrollMode.AUTO,
            ),  
)
        
        self.page.show_dialog(dialog)
        
    def final_add_click(self , id , status):
        self.add_final_factor_handler(id , status)
        
    def set_final_factor_button_handler(self , handler):
        # این تابع اون دستوراتی که باعث ثبت نهایی میشوند را نگه میداره2
        self.final_factor_handler = handler
        self.add_final_factor_handler = handler   
        print("تابع هندلر جددددیییید اجرا شد ")
     
            
    # def show_report(self , reports):
    #     for report in reports:
    #         row= ft.DataRow(
    #             cells=[
    #             ft.DataCell(ft.Text(str(report[0]))),
    #             ft.DataCell(ft.Text(str(report[1]))),
    #             ft.DataCell(ft.Text(str(report[2]))),
    #             ft.DataCell(ft.Text(str(report[3]))),
    #             ft.DataCell(
    #             ft.Row(
    #                 [ft.IconButton(icon=ft.Icons.EDIT,tooltip="ویرایش" , on_click=lambda e, reminder_id=reminder[0]: self.edit_click(reminder_id)),
    #                     ft.IconButton(icon=ft.Icons.DELETE,tooltip="حذف", on_click=lambda e , reminder_id=reminder[0]: self.delete_click(reminder_id)),
    #                     ]))   
    #             ]  
    #         )
        
def initialize_ui(page: ft.Page):
    return UserInterface(page)
# این یک تابع برای ساخت پنجره است 