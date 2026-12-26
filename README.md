🛒 E-Commerce Online Shopping Website

A full-stack E-Commerce Online Shopping Web Application developed using Python, Django, MySQL, HTML5, CSS3, and JavaScript. This project provides an online shopping platform where users can browse products, explore different categories, search for products, manage shopping carts, and proceed to checkout.

---

📌 Project Overview

The E-Commerce Online Shopping Website is designed to provide users with a simple and user-friendly online shopping experience.

Users can register, log in, browse available products, search and filter products by category, add products to their shopping cart, update quantities, and remove items from the cart.

The application uses Django as the backend framework and MySQL as the database to manage application data.

---

🚀 Features

👤 User Features

- User Registration
- User Login and Logout
- Browse All Products
- View Products by Category
- Search Products
- Filter Products by Category
- View Product Details and Images
- Add Products to Shopping Cart
- Update Product Quantities
- Remove Products from Cart
- View Cart Total
- Checkout Option

🛠️ Admin Features

- Admin Login
- Manage Product Categories
- Add and Manage Products
- Upload Product Images
- Manage Product Information
- Manage Shopping Data

---

🛒 Shopping Workflow

The application follows a simple online shopping workflow:

User Registration / Login
↓
Browse Product Categories
↓
View Available Products
↓
Search / Filter Products
↓
Add Products to Cart
↓
View Shopping Cart
↓
Update Product Quantity
↓
Calculate Total Amount
↓
Proceed to Checkout

---

🧱 Project Structure

E_Commerce_Project/
│
├── manage.py
│
├── products/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── templates/
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── categories.html
│   ├── products.html
│   └── cart.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── media/
│   └── products/
│
├── E_Commerce_Project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── README.md

---

🗄️ Database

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

🛠️ Technologies Used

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

⚙️ Installation and Setup

Requirements

- Python 3.x
- Django
- MySQL Server
- Visual Studio Code
- Git

Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Navigate to Project Folder

cd E_Commerce_Project

Step 3: Create Virtual Environment

python -m venv venv

Step 4: Activate Virtual Environment

Windows:

venv\Scripts\activate

Step 5: Install Django

pip install django mysqlclient

Step 6: Configure MySQL Database

Create a MySQL database and configure the database credentials in "settings.py".

Step 7: Apply Migrations

python manage.py makemigrations
python manage.py migrate

Step 8: Run the Development Server

python manage.py runserver

Open your browser and visit:

http://127.0.0.1:8000/

---

🎯 Project Objective

The main objective of this project is to gain practical experience in full-stack web application development using Python and Django.

This project demonstrates how frontend technologies, backend frameworks, and relational databases work together to develop a real-world online shopping application.

It also provides practical knowledge of:

- Django Web Development
- Database Management using MySQL
- User Authentication
- CRUD Operations
- Product and Category Management
- Shopping Cart Functionality
- Frontend and Backend Integration
- Git and GitHub Version Control

---

🔮 Future Enhancements

- Online Payment Gateway Integration
- Order Tracking
- Order History
- Product Reviews and Ratings
- Wishlist Functionality
- Email Notifications
- Responsive UI Improvements
- Deployment to Cloud Platforms

---

👨‍💻 Author

Gopi Kallapalli

Python Full Stack Developer Learner

Technologies: Python | Django | MySQL | HTML5 | CSS3 | JavaScript | Git | GitHub

---

📄 License

This project is developed for educational and learning purposes.
