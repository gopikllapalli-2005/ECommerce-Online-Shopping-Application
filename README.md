🛒 E-Commerce Online Shopping Application

A full-stack E-Commerce Online Shopping Web Application developed using Python, Django, MySQL, HTML5, CSS3, and JavaScript. This application provides an online shopping platform where users can browse products, explore different categories, search for products, manage shopping carts, and proceed to checkout.

---

📌 1. Project Overview

The E-Commerce Online Shopping Application is designed to provide users with a simple and user-friendly online shopping experience.

Users can register, log in, browse available products, search and filter products by category, add products to their shopping cart, update quantities, and remove items from the cart.

The application uses Django as the backend framework and MySQL as the database to manage application data.

---

🚀 2. Features

👤 User Features

- User Registration
- User Login and Logout
- Browse Available Products
- View Products by Category
- Search Products
- Filter Products by Category
- View Product Details and Images
- Add Products to Shopping Cart
- Update Product Quantities
- Remove Products from Cart
- View Cart Subtotal
- Checkout Option

🛠️ Admin Features

- Admin Login
- Manage Product Categories
- Add and Manage Products
- Upload Product Images
- Manage Product Information
- Manage Shopping Data

---

🔄 3. Project Workflow

The application follows a structured online shopping workflow.

              START
                |
                v
        User Registration
                |
                v
            User Login
                |
                v
      Browse Product Categories
                |
                v
          View Products
                |
                v
      Search / Filter Products
                |
                v
         Select a Product
                |
                v
       Add to Shopping Cart
                |
                v
        View Shopping Cart
                |
                v
     Update Product Quantity
                |
                v
       Remove Items if Needed
                |
                v
      Calculate Cart Subtotal
                |
                v
       Proceed to Checkout
                |
                v
               END

Workflow Explanation

1. User Registration: New users can create an account.
2. User Login: Registered users can log in to the application.
3. Browse Categories: Users can explore different product categories.
4. View Products: Users can view available products and images.
5. Search and Filter: Users can search for products and filter them by category.
6. Add to Cart: Users can add selected products to their shopping cart.
7. Manage Cart: Users can update product quantities or remove items.
8. Calculate Total: The application calculates the shopping cart subtotal.
9. Checkout: Users can proceed to the checkout process.

---

🧱 4. Project Structure

ECommerce-Online-Shopping-Application/
│
├── ecommerce/
│   │
│   ├── manage.py
│   │
│   ├── products/
│   │   ├── migrations/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── tests.py
│   │
│   ├── templates/
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── categories.html
│   │   ├── products.html
│   │   └── cart.html
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   ├── js/
│   │   │   └── script.js
│   │   └── images/
│   │
│   ├── media/
│   │   └── products/
│   │
│   └── E_Commerce_Project/
│       ├── settings.py
│       ├── urls.py
│       ├── asgi.py
│       └── wsgi.py
│
└── README.md

Folder Description

- products/ – Contains application models, views, URLs, and database logic.
- templates/ – Stores HTML templates.
- static/ – Contains CSS, JavaScript, and static images.
- media/ – Stores uploaded product images.
- E_Commerce_Project/ – Contains Django project configuration files.
- manage.py – Used to execute Django management commands.

---

🗄️ 5. Database

The project uses MySQL as its relational database.

The database manages the following information:

- User Information
- Product Categories
- Product Details
- Product Images
- Shopping Cart
- Order Information
- Order Items

---

🛠️ 6. Technologies Used

Frontend

- HTML5
- CSS3
- JavaScript

Backend

- Python
- Django Framework

Database

- MySQL

Development Tools

- Visual Studio Code
- Git
- GitHub
- MySQL Command Line Client

---

⚙️ 7. Installation and Setup

Requirements

- Python 3.x
- Django
- MySQL Server
- Visual Studio Code
- Git

Step 1: Clone the Repository

git clone https://github.com/gopikllapalli-2005/ECommerce-Online-Shopping-Application.git

Step 2: Navigate to Project Folder

cd ECommerce-Online-Shopping-Application

Step 3: Navigate to Django Project Folder

cd ecommerce

Step 4: Create Virtual Environment

python -m venv venv

Step 5: Activate Virtual Environment

For Windows:

venv\Scripts\activate

Step 6: Install Dependencies

pip install django mysqlclient

Step 7: Configure MySQL Database

Create a MySQL database and configure the database credentials in Django's "settings.py" file.

Step 8: Apply Migrations

python manage.py makemigrations
python manage.py migrate

Step 9: Run the Development Server

python manage.py runserver

Open your browser and visit:

http://127.0.0.1:8000/

---

🎯 8. Project Objective

The main objective of this project is to gain practical experience in full-stack web application development using Python and Django.

This project demonstrates how frontend technologies, backend frameworks, and relational databases work together to develop a real-world online shopping application.

Learning Outcomes

- Django Web Development
- Database Management using MySQL
- User Authentication
- CRUD Operations
- Product and Category Management
- Shopping Cart Functionality
- Frontend and Backend Integration
- Git and GitHub Version Control

---

🔮 9. Future Enhancements

- Online Payment Gateway Integration
- Order Tracking
- Order History
- Product Reviews and Ratings
- Wishlist Functionality
- Email Notifications
- Responsive UI Improvements
- Deployment to Cloud Platforms

---

👨‍💻 10. Author

Gopi Kallapalli

Python Full Stack Developer Learner

Technologies: Python | Django | MySQL | HTML5 | CSS3 | JavaScript | Git | GitHub

GitHub Repository:

https://github.com/gopikllapalli-2005/ECommerce-Online-Shopping-Application

---

📄 License

This project is developed for educational and learning purposes.
