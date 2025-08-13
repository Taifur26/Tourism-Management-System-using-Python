import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import json
import os
from collections import defaultdict

class TourismManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Tourism Management System")
        self.root.geometry("1200x700")
        self.root.configure(bg='#1a1a2e')
        
        # Data storage
        self.destinations = []
        self.customers = []
        self.bookings = []
        self.current_user = None
        
        # Set up styles
        self.setup_styles()
        
        # Load data if exists
        self.load_data()
        
        # Add sample destinations if none exist
        if not self.destinations:
            self.add_sample_destinations()
        
        # Create main interface
        self.create_main_interface()
        
    def setup_styles(self):
        """Set up custom styles for the application"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure Treeview style for destinations
        style.configure("Dest.Treeview", background='#16213e', foreground='white', 
                       fieldbackground='#16213e', borderwidth=0, font=('Arial', 10))
        style.configure("Dest.Treeview.Heading", background='#0f3460', foreground='white', 
                       font=('Arial', 10, 'bold'))
        
        # Configure Treeview style for customers
        style.configure("Cust.Treeview", background='#16213e', foreground='white', 
                       fieldbackground='#16213e', borderwidth=0, font=('Arial', 10))
        style.configure("Cust.Treeview.Heading", background='#0f3460', foreground='white', 
                       font=('Arial', 10, 'bold'))
        
        # Configure Treeview style for bookings
        style.configure("Booking.Treeview", background='#16213e', foreground='white', 
                       fieldbackground='#16213e', borderwidth=0, font=('Arial', 10))
        style.configure("Booking.Treeview.Heading", background='#0f3460', foreground='white', 
                       font=('Arial', 10, 'bold'))
        
        # Configure default Treeview style
        style.configure("Treeview", background='#16213e', foreground='white', 
                       fieldbackground='#16213e', borderwidth=0, font=('Arial', 10))
        style.configure("Treeview.Heading", background='#0f3460', foreground='white', 
                       font=('Arial', 10, 'bold'))
        style.map('Treeview', background=[('selected', '#4fbdba')])
    
    def add_sample_destinations(self):
        """Add sample destinations for testing"""
        sample_destinations = [
            {
                'id': 'D001',
                'name': 'Bali Beach Resort',
                'location': 'Bali, Indonesia',
                'description': 'Beautiful beach resort with stunning ocean views',
                'price': 1200.00,
                'duration': 7,
                'rating': 4.8,
                'image_url': ''
            },
            {
                'id': 'D002',
                'name': 'Paris City Tour',
                'location': 'Paris, France',
                'description': 'Romantic city tour including Eiffel Tower and Louvre',
                'price': 1500.00,
                'duration': 5,
                'rating': 4.7,
                'image_url': ''
            },
            {
                'id': 'D003',
                'name': 'Tokyo Adventure',
                'location': 'Tokyo, Japan',
                'description': 'Explore the vibrant culture and technology of Tokyo',
                'price': 2000.00,
                'duration': 10,
                'rating': 4.9,
                'image_url': ''
            }
        ]
        
        self.destinations.extend(sample_destinations)
        self.save_data()
    
    def load_data(self):
        """Load data from JSON files"""
        try:
            if os.path.exists('destinations.json'):
                with open('destinations.json', 'r') as f:
                    self.destinations = json.load(f)
            
            if os.path.exists('customers.json'):
                with open('customers.json', 'r') as f:
                    self.customers = json.load(f)
            
            if os.path.exists('bookings.json'):
                with open('bookings.json', 'r') as f:
                    self.bookings = json.load(f)
        except Exception as e:
            print(f"Error loading data: {e}")
            # Initialize empty lists if files don't exist or are corrupted
            self.destinations = []
            self.customers = []
            self.bookings = []
    
    def save_data(self):
        """Save data to JSON files"""
        try:
            with open('destinations.json', 'w') as f:
                json.dump(self.destinations, f, indent=4)
            
            with open('customers.json', 'w') as f:
                json.dump(self.customers, f, indent=4)
            
            with open('bookings.json', 'w') as f:
                json.dump(self.bookings, f, indent=4)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save data: {str(e)}")
    
    def create_main_interface(self):
        """Create the main dashboard interface"""
        # Clear root
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Header with gradient effect
        header_frame = tk.Frame(self.root, bg='#16213e', height=100)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        # Title with shadow effect
        title_frame = tk.Frame(header_frame, bg='#16213e')
        title_frame.pack(expand=True)
        
        title_label = tk.Label(title_frame, text="🌍 Tourism Management System", 
                              font=('Arial', 28, 'bold'), bg='#16213e', fg='#00d2ff')
        title_label.pack()
        
        # Subtitle
        subtitle_label = tk.Label(title_frame, text="Your Complete Travel Solution", 
                                 font=('Arial', 12), bg='#16213e', fg='#a8dadc')
        subtitle_label.pack()
        
        # Centered Navigation frame
        nav_frame = tk.Frame(self.root, bg='#0f3460', height=80)
        nav_frame.pack(fill='x')
        
        # Navigation buttons container for centering
        nav_container = tk.Frame(nav_frame, bg='#0f3460')
        nav_container.pack(expand=True)
        
        # Navigation buttons with enhanced styling
        nav_buttons = [
            ("📊 Dashboard", self.show_dashboard, '#4fbdba'),
            ("🏖️ Destinations", self.show_destinations, '#7ec8e3'),
            ("👥 Customers", self.show_customers, '#4fbdba'),
            ("📋 Bookings", self.show_bookings, '#7ec8e3'),
            ("📈 Reports", self.show_reports, '#4fbdba'),
            ("🔍 Search", self.show_search, '#7ec8e3')
        ]
        
        for i, (text, command, color) in enumerate(nav_buttons):
            btn = tk.Button(nav_container, text=text, command=command,
                           font=('Arial', 12, 'bold'), bg=color, fg='white',
                           relief='flat', padx=25, pady=12, cursor='hand2',
                           activebackground='#3a7ca5', activeforeground='white')
            btn.grid(row=0, column=i, padx=5, pady=15)
            
            # Hover effects
            btn.bind('<Enter>', lambda e, b=btn, c=color: b.config(bg='#3a7ca5'))
            btn.bind('<Leave>', lambda e, b=btn, c=color: b.config(bg=c))
        
        # Content frame with gradient background
        self.content_frame = tk.Frame(self.root, bg='#1a1a2e')
        self.content_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Footer with credit
        footer_frame = tk.Frame(self.root, bg='#16213e', height=40)
        footer_frame.pack(fill='x', side='bottom')
        footer_frame.pack_propagate(False)
        
        credit_label = tk.Label(footer_frame, text="Created by Taifur Rahman Nur", 
                               font=('Arial', 10), bg='#16213e', fg='#a8dadc')
        credit_label.pack(expand=True)
        
        # Show dashboard by default
        self.show_dashboard()
    
    def show_dashboard(self):
        """Display dashboard with statistics"""
        self.clear_content()
        
        # Welcome message
        welcome_frame = tk.Frame(self.content_frame, bg='#1a1a2e')
        welcome_frame.pack(fill='x', pady=10)
        
        welcome_label = tk.Label(welcome_frame, text="Welcome to Tourism Management System", 
                                font=('Arial', 20, 'bold'), bg='#1a1a2e', fg='#00d2ff')
        welcome_label.pack()
        
        date_label = tk.Label(welcome_frame, text=datetime.now().strftime("%A, %B %d, %Y"), 
                             font=('Arial', 12), bg='#1a1a2e', fg='#a8dadc')
        date_label.pack()
        
        # Stats cards with enhanced design
        stats_frame = tk.Frame(self.content_frame, bg='#1a1a2e')
        stats_frame.pack(fill='x', pady=20)
        
        # Calculate statistics
        total_destinations = len(self.destinations)
        total_customers = len(self.customers)
        total_bookings = len(self.bookings)
        total_revenue = sum(booking.get('total_price', 0) for booking in self.bookings)
        
        stats = [
            ("🏖️ Destinations", total_destinations, '#4fbdba', 'Manage all travel destinations'),
            ("👥 Customers", total_customers, '#7ec8e3', 'Track customer information'),
            ("📋 Bookings", total_bookings, '#4fbdba', 'Monitor booking activities'),
            ("💰 Revenue", f"${total_revenue:,.2f}", '#7ec8e3', 'Total revenue generated')
        ]
        
        for i, (title, value, color, desc) in enumerate(stats):
            card_frame = tk.Frame(stats_frame, bg='#16213e', relief='raised', bd=2)
            card_frame.pack(side='left', fill='both', expand=True, padx=10)
            
            # Card header
            header = tk.Frame(card_frame, bg=color, height=5)
            header.pack(fill='x')
            header.pack_propagate(False)
            
            # Card content
            content_frame = tk.Frame(card_frame, bg='#16213e')
            content_frame.pack(fill='both', expand=True, padx=15, pady=15)
            
            tk.Label(content_frame, text=title, font=('Arial', 14, 'bold'), 
                    bg='#16213e', fg='white').pack()
            tk.Label(content_frame, text=str(value), font=('Arial', 28, 'bold'), 
                    bg='#16213e', fg=color).pack(pady=5)
            tk.Label(content_frame, text=desc, font=('Arial', 10), 
                    bg='#16213e', fg='#a8dadc').pack()
        
        # Recent bookings section
        recent_frame = tk.LabelFrame(self.content_frame, text="Recent Bookings", 
                                   font=('Arial', 16, 'bold'), bg='#1a1a2e', 
                                   fg='white', bd=2, relief='groove')
        recent_frame.pack(fill='both', expand=True, pady=20)
        
        # Create treeview for recent bookings with custom styling
        columns = ('Booking ID', 'Customer', 'Destination', 'Date', 'Price')
        tree = ttk.Treeview(recent_frame, columns=columns, show='headings', height=12)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=200)
        
        # Add recent bookings
        recent_bookings = sorted(self.bookings, key=lambda x: x.get('booking_date', ''), reverse=True)[:10]
        for booking in recent_bookings:
            tree.insert('', 'end', values=(
                booking.get('booking_id', ''),
                booking.get('customer_name', ''),
                booking.get('destination_name', ''),
                booking.get('booking_date', ''),
                f"${booking.get('total_price', 0):,.2f}"
            ))
        
        tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree, orient='vertical', command=tree.yview)
        scrollbar.pack(side='right', fill='y')
        tree.configure(yscrollcommand=scrollbar.set)
    
    def show_destinations(self):
        """Display destinations management"""
        self.clear_content()
        
        # Title section
        title_frame = tk.Frame(self.content_frame, bg='#1a1a2e')
        title_frame.pack(fill='x', pady=10)
        
        tk.Label(title_frame, text="Destination Management", 
                font=('Arial', 24, 'bold'), bg='#1a1a2e', fg='#00d2ff').pack(side='left')
        
        add_btn = tk.Button(title_frame, text="➕ Add Destination", command=self.add_destination,
                           font=('Arial', 12, 'bold'), bg='#4fbdba', fg='white', 
                           padx=20, pady=8, cursor='hand2', relief='flat')
        add_btn.pack(side='right')
        
        # Destinations list with enhanced design
        list_frame = tk.Frame(self.content_frame, bg='#16213e', relief='raised', bd=2)
        list_frame.pack(fill='both', expand=True)
        
        # Header
        header = tk.Frame(list_frame, bg='#4fbdba', height=5)
        header.pack(fill='x')
        
        # Treeview with custom styling
        columns = ('ID', 'Name', 'Location', 'Price', 'Duration', 'Rating')
        tree = ttk.Treeview(list_frame, columns=columns, show='headings', 
                           style="Dest.Treeview", height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=180)
        
        # Add destinations
        for dest in self.destinations:
            tree.insert('', 'end', values=(
                dest.get('id', ''),
                dest.get('name', ''),
                dest.get('location', ''),
                f"${dest.get('price', 0):,.2f}",
                f"{dest.get('duration', 0)} days",
                f"⭐ {dest.get('rating', 0)}"
            ))
        
        tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Buttons frame with enhanced styling
        btn_frame = tk.Frame(list_frame, bg='#16213e')
        btn_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(btn_frame, text="✏️ Edit", command=lambda: self.edit_destination(tree),
                 font=('Arial', 10, 'bold'), bg='#7ec8e3', fg='white', 
                 padx=15, pady=5, cursor='hand2').pack(side='left', padx=5)
        tk.Button(btn_frame, text="🗑️ Delete", command=lambda: self.delete_destination(tree),
                 font=('Arial', 10, 'bold'), bg='#e74c3c', fg='white', 
                 padx=15, pady=5, cursor='hand2').pack(side='left', padx=5)
    
    def add_destination(self):
        """Add new destination dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Destination")
        dialog.geometry("500x600")
        dialog.configure(bg='#1a1a2e')
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Dialog header
        header = tk.Frame(dialog, bg='#4fbdba', height=50)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="Add New Destination", font=('Arial', 16, 'bold'), 
                bg='#4fbdba', fg='white').pack(expand=True)
        
        # Form container
        form_frame = tk.Frame(dialog, bg='#16213e')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Form fields
        fields = [
            ("Name:", "name"),
            ("Location:", "location"),
            ("Description:", "description"),
            ("Price ($):", "price"),
            ("Duration (days):", "duration"),
            ("Rating (1-5):", "rating"),
            ("Image URL:", "image_url")
        ]
        
        entries = {}
        for i, (label, key) in enumerate(fields):
            tk.Label(form_frame, text=label, font=('Arial', 12, 'bold'), 
                    bg='#16213e', fg='white').grid(row=i, column=0, sticky='w', padx=10, pady=8)
            if key == "description":
                entry = scrolledtext.ScrolledText(form_frame, width=35, height=5, 
                                                 bg='#0f3460', fg='white', 
                                                 font=('Arial', 10))
                entry.grid(row=i, column=1, padx=10, pady=8)
            else:
                entry = tk.Entry(form_frame, font=('Arial', 12), width=35, 
                               bg='#0f3460', fg='white', insertbackground='white')
                entry.grid(row=i, column=1, padx=10, pady=8)
            entries[key] = entry
        
        def save_destination():
            try:
                # Get values from entries
                name = entries['name'].get().strip()
                location = entries['location'].get().strip()
                description = entries['description'].get('1.0', tk.END).strip()
                price_str = entries['price'].get().strip()
                duration_str = entries['duration'].get().strip()
                rating_str = entries['rating'].get().strip()
                image_url = entries['image_url'].get().strip()
                
                # Validate required fields
                if not name or not location or not price_str or not duration_str or not rating_str:
                    messagebox.showerror("Error", "Please fill all required fields")
                    return
                
                # Convert to appropriate types
                price = float(price_str)
                duration = int(duration_str)
                rating = float(rating_str)
                
                # Validate ranges
                if price <= 0:
                    messagebox.showerror("Error", "Price must be greater than 0")
                    return
                if duration <= 0:
                    messagebox.showerror("Error", "Duration must be greater than 0")
                    return
                if rating < 1 or rating > 5:
                    messagebox.showerror("Error", "Rating must be between 1 and 5")
                    return
                
                # Generate ID
                dest_id = f"D{len(self.destinations) + 1:03d}"
                
                # Create new destination
                new_dest = {
                    'id': dest_id,
                    'name': name,
                    'location': location,
                    'description': description,
                    'price': price,
                    'duration': duration,
                    'rating': rating,
                    'image_url': image_url
                }
                
                # Add to list and save
                self.destinations.append(new_dest)
                self.save_data()
                
                # Show success message
                messagebox.showinfo("Success", "Destination added successfully!")
                
                # Close dialog and refresh view
                dialog.destroy()
                self.show_destinations()
                
            except ValueError as e:
                messagebox.showerror("Error", f"Invalid input: {str(e)}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add destination: {str(e)}")
        
        # Save button
        save_btn = tk.Button(form_frame, text="💾 Save Destination", command=save_destination,
                            font=('Arial', 12, 'bold'), bg='#4fbdba', fg='white', 
                            padx=20, pady=10, cursor='hand2')
        save_btn.grid(row=len(fields), column=0, columnspan=2, pady=20)
    
    def edit_destination(self, tree):
        """Edit selected destination"""
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a destination to edit")
            return
        
        # Get selected destination data
        item = tree.item(selected[0])
        dest_id = item['values'][0]
        dest = next((d for d in self.destinations if d['id'] == dest_id), None)
        
        if not dest:
            return
        
        # Create edit dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Destination")
        dialog.geometry("500x600")
        dialog.configure(bg='#1a1a2e')
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Dialog header
        header = tk.Frame(dialog, bg='#7ec8e3', height=50)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="Edit Destination", font=('Arial', 16, 'bold'), 
                bg='#7ec8e3', fg='white').pack(expand=True)
        
        # Form container
        form_frame = tk.Frame(dialog, bg='#16213e')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Form fields with pre-filled values
        fields = [
            ("Name:", "name", dest['name']),
            ("Location:", "location", dest['location']),
            ("Description:", "description", dest['description']),
            ("Price ($):", "price", str(dest['price'])),
            ("Duration (days):", "duration", str(dest['duration'])),
            ("Rating (1-5):", "rating", str(dest['rating'])),
            ("Image URL:", "image_url", dest.get('image_url', ''))
        ]
        
        entries = {}
        for i, (label, key, value) in enumerate(fields):
            tk.Label(form_frame, text=label, font=('Arial', 12, 'bold'), 
                    bg='#16213e', fg='white').grid(row=i, column=0, sticky='w', padx=10, pady=8)
            if key == "description":
                entry = scrolledtext.ScrolledText(form_frame, width=35, height=5, 
                                                 bg='#0f3460', fg='white', 
                                                 font=('Arial', 10))
                entry.insert('1.0', value)
                entry.grid(row=i, column=1, padx=10, pady=8)
            else:
                entry = tk.Entry(form_frame, font=('Arial', 12), width=35, 
                               bg='#0f3460', fg='white', insertbackground='white')
                entry.insert(0, value)
                entry.grid(row=i, column=1, padx=10, pady=8)
            entries[key] = entry
        
        def update_destination():
            try:
                # Get values from entries
                name = entries['name'].get().strip()
                location = entries['location'].get().strip()
                description = entries['description'].get('1.0', tk.END).strip()
                price_str = entries['price'].get().strip()
                duration_str = entries['duration'].get().strip()
                rating_str = entries['rating'].get().strip()
                image_url = entries['image_url'].get().strip()
                
                # Validate required fields
                if not name or not location or not price_str or not duration_str or not rating_str:
                    messagebox.showerror("Error", "Please fill all required fields")
                    return
                
                # Convert to appropriate types
                price = float(price_str)
                duration = int(duration_str)
                rating = float(rating_str)
                
                # Validate ranges
                if price <= 0:
                    messagebox.showerror("Error", "Price must be greater than 0")
                    return
                if duration <= 0:
                    messagebox.showerror("Error", "Duration must be greater than 0")
                    return
                if rating < 1 or rating > 5:
                    messagebox.showerror("Error", "Rating must be between 1 and 5")
                    return
                
                # Update destination
                dest['name'] = name
                dest['location'] = location
                dest['description'] = description
                dest['price'] = price
                dest['duration'] = duration
                dest['rating'] = rating
                dest['image_url'] = image_url
                
                # Save changes
                self.save_data()
                
                # Show success message
                messagebox.showinfo("Success", "Destination updated successfully!")
                
                # Close dialog and refresh view
                dialog.destroy()
                self.show_destinations()
                
            except ValueError as e:
                messagebox.showerror("Error", f"Invalid input: {str(e)}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update destination: {str(e)}")
        
        # Update button
        update_btn = tk.Button(form_frame, text="💾 Update Destination", command=update_destination,
                             font=('Arial', 12, 'bold'), bg='#7ec8e3', fg='white', 
                             padx=20, pady=10, cursor='hand2')
        update_btn.grid(row=len(fields), column=0, columnspan=2, pady=20)
    
    def delete_destination(self, tree):
        """Delete selected destination"""
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a destination to delete")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this destination?"):
            item = tree.item(selected[0])
            dest_id = item['values'][0]
            self.destinations = [d for d in self.destinations if d['id'] != dest_id]
            self.save_data()
            messagebox.showinfo("Success", "Destination deleted successfully!")
            self.show_destinations()
    
    def show_customers(self):
        """Display customers management"""
        self.clear_content()
        
        # Title section
        title_frame = tk.Frame(self.content_frame, bg='#1a1a2e')
        title_frame.pack(fill='x', pady=10)
        
        tk.Label(title_frame, text="Customer Management", 
                font=('Arial', 24, 'bold'), bg='#1a1a2e', fg='#00d2ff').pack(side='left')
        
        add_btn = tk.Button(title_frame, text="➕ Add Customer", command=self.add_customer,
                           font=('Arial', 12, 'bold'), bg='#4fbdba', fg='white', 
                           padx=20, pady=8, cursor='hand2', relief='flat')
        add_btn.pack(side='right')
        
        # Customers list with enhanced design
        list_frame = tk.Frame(self.content_frame, bg='#16213e', relief='raised', bd=2)
        list_frame.pack(fill='both', expand=True)
        
        # Header
        header = tk.Frame(list_frame, bg='#7ec8e3', height=5)
        header.pack(fill='x')
        
        # Treeview with custom styling
        columns = ('ID', 'Name', 'Email', 'Phone', 'Bookings')
        tree = ttk.Treeview(list_frame, columns=columns, show='headings', 
                           style="Cust.Treeview", height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=200)
        
        # Add customers
        for customer in self.customers:
            booking_count = len([b for b in self.bookings if b.get('customer_id') == customer.get('id')])
            tree.insert('', 'end', values=(
                customer.get('id', ''),
                customer.get('name', ''),
                customer.get('email', ''),
                customer.get('phone', ''),
                booking_count
            ))
        
        tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Buttons frame with enhanced styling
        btn_frame = tk.Frame(list_frame, bg='#16213e')
        btn_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(btn_frame, text="✏️ Edit", command=lambda: self.edit_customer(tree),
                 font=('Arial', 10, 'bold'), bg='#7ec8e3', fg='white', 
                 padx=15, pady=5, cursor='hand2').pack(side='left', padx=5)
        tk.Button(btn_frame, text="🗑️ Delete", command=lambda: self.delete_customer(tree),
                 font=('Arial', 10, 'bold'), bg='#e74c3c', fg='white', 
                 padx=15, pady=5, cursor='hand2').pack(side='left', padx=5)
        tk.Button(btn_frame, text="📋 View Bookings", command=lambda: self.view_customer_bookings(tree),
                 font=('Arial', 10, 'bold'), bg='#9b59b6', fg='white', 
                 padx=15, pady=5, cursor='hand2').pack(side='left', padx=5)
    
    def add_customer(self):
        """Add new customer dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Customer")
        dialog.geometry("450x400")
        dialog.configure(bg='#1a1a2e')
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Dialog header
        header = tk.Frame(dialog, bg='#4fbdba', height=50)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="Add New Customer", font=('Arial', 16, 'bold'), 
                bg='#4fbdba', fg='white').pack(expand=True)
        
        # Form container
        form_frame = tk.Frame(dialog, bg='#16213e')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Form fields
        fields = [
            ("Name:", "name"),
            ("Email:", "email"),
            ("Phone:", "phone"),
            ("Address:", "address")
        ]
        
        entries = {}
        for i, (label, key) in enumerate(fields):
            tk.Label(form_frame, text=label, font=('Arial', 12, 'bold'), 
                    bg='#16213e', fg='white').grid(row=i, column=0, sticky='w', padx=10, pady=8)
            entry = tk.Entry(form_frame, font=('Arial', 12), width=35, 
                           bg='#0f3460', fg='white', insertbackground='white')
            entry.grid(row=i, column=1, padx=10, pady=8)
            entries[key] = entry
        
        def save_customer():
            try:
                # Get values from entries
                name = entries['name'].get().strip()
                email = entries['email'].get().strip()
                phone = entries['phone'].get().strip()
                address = entries['address'].get().strip()
                
                # Validate required fields
                if not name or not email or not phone:
                    messagebox.showerror("Error", "Please fill all required fields")
                    return
                
                # Generate ID
                cust_id = f"C{len(self.customers) + 1:03d}"
                
                # Create new customer
                new_customer = {
                    'id': cust_id,
                    'name': name,
                    'email': email,
                    'phone': phone,
                    'address': address
                }
                
                # Add to list and save
                self.customers.append(new_customer)
                self.save_data()
                
                # Show success message
                messagebox.showinfo("Success", "Customer added successfully!")
                
                # Close dialog and refresh view
                dialog.destroy()
                self.show_customers()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add customer: {str(e)}")
        
        # Save button
        save_btn = tk.Button(form_frame, text="💾 Save Customer", command=save_customer,
                            font=('Arial', 12, 'bold'), bg='#4fbdba', fg='white', 
                            padx=20, pady=10, cursor='hand2')
        save_btn.grid(row=len(fields), column=0, columnspan=2, pady=20)
    
    def edit_customer(self, tree):
        """Edit selected customer"""
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a customer to edit")
            return
        
        item = tree.item(selected[0])
        cust_id = item['values'][0]
        customer = next((c for c in self.customers if c['id'] == cust_id), None)
        
        if not customer:
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Customer")
        dialog.geometry("450x400")
        dialog.configure(bg='#1a1a2e')
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Dialog header
        header = tk.Frame(dialog, bg='#7ec8e3', height=50)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="Edit Customer", font=('Arial', 16, 'bold'), 
                bg='#7ec8e3', fg='white').pack(expand=True)
        
        # Form container
        form_frame = tk.Frame(dialog, bg='#16213e')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Form fields with pre-filled values
        fields = [
            ("Name:", "name", customer['name']),
            ("Email:", "email", customer['email']),
            ("Phone:", "phone", customer['phone']),
            ("Address:", "address", customer['address'])
        ]
        
        entries = {}
        for i, (label, key, value) in enumerate(fields):
            tk.Label(form_frame, text=label, font=('Arial', 12, 'bold'), 
                    bg='#16213e', fg='white').grid(row=i, column=0, sticky='w', padx=10, pady=8)
            entry = tk.Entry(form_frame, font=('Arial', 12), width=35, 
                           bg='#0f3460', fg='white', insertbackground='white')
            entry.insert(0, value)
            entry.grid(row=i, column=1, padx=10, pady=8)
            entries[key] = entry
        
        def update_customer():
            try:
                # Get values from entries
                name = entries['name'].get().strip()
                email = entries['email'].get().strip()
                phone = entries['phone'].get().strip()
                address = entries['address'].get().strip()
                
                # Validate required fields
                if not name or not email or not phone:
                    messagebox.showerror("Error", "Please fill all required fields")
                    return
                
                # Update customer
                customer['name'] = name
                customer['email'] = email
                customer['phone'] = phone
                customer['address'] = address
                
                # Save changes
                self.save_data()
                
                # Show success message
                messagebox.showinfo("Success", "Customer updated successfully!")
                
                # Close dialog and refresh view
                dialog.destroy()
                self.show_customers()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update customer: {str(e)}")
        
        # Update button
        update_btn = tk.Button(form_frame, text="💾 Update Customer", command=update_customer,
                              font=('Arial', 12, 'bold'), bg='#7ec8e3', fg='white', 
                              padx=20, pady=10, cursor='hand2')
        update_btn.grid(row=len(fields), column=0, columnspan=2, pady=20)
    
    def delete_customer(self, tree):
        """Delete selected customer"""
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a customer to delete")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this customer?"):
            item = tree.item(selected[0])
            cust_id = item['values'][0]
            self.customers = [c for c in self.customers if c['id'] != cust_id]
            self.save_data()
            messagebox.showinfo("Success", "Customer deleted successfully!")
            self.show_customers()
    
    def view_customer_bookings(self, tree):
        """View bookings for selected customer"""
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a customer")
            return
        
        item = tree.item(selected[0])
        cust_id = item['values'][0]
        customer = next((c for c in self.customers if c['id'] == cust_id), None)
        
        if not customer:
            return
        
        # Create bookings window
        bookings_window = tk.Toplevel(self.root)
        bookings_window.title(f"Bookings for {customer['name']}")
        bookings_window.geometry("900x600")
        bookings_window.configure(bg='#1a1a2e')
        
        # Window header
        header = tk.Frame(bookings_window, bg='#9b59b6', height=50)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text=f"📋 Bookings for {customer['name']}", 
                font=('Arial', 16, 'bold'), bg='#9b59b6', fg='white').pack(expand=True)
        
        # Bookings list
        list_frame = tk.Frame(bookings_window, bg='#16213e', relief='raised', bd=2)
        list_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Treeview with custom styling
        columns = ('Booking ID', 'Destination', 'Date', 'Travelers', 'Price', 'Status')
        tree_bookings = ttk.Treeview(list_frame, columns=columns, show='headings', 
                                    style="Booking.Treeview", height=15)
        
        for col in columns:
            tree_bookings.heading(col, text=col)
            tree_bookings.column(col, width=140)
        
        # Add customer bookings
        customer_bookings = [b for b in self.bookings if b.get('customer_id') == cust_id]
        for booking in customer_bookings:
            tree_bookings.insert('', 'end', values=(
                booking.get('booking_id', ''),
                booking.get('destination_name', ''),
                booking.get('booking_date', ''),
                booking.get('travelers', 0),
                f"${booking.get('total_price', 0):,.2f}",
                booking.get('status', 'Pending')
            ))
        
        tree_bookings.pack(fill='both', expand=True, padx=10, pady=10)
    
    def show_bookings(self):
        """Display bookings management"""
        self.clear_content()
        
        # Title section
        title_frame = tk.Frame(self.content_frame, bg='#1a1a2e')
        title_frame.pack(fill='x', pady=10)
        
        tk.Label(title_frame, text="Booking Management", 
                font=('Arial', 24, 'bold'), bg='#1a1a2e', fg='#00d2ff').pack(side='left')
        
        add_btn = tk.Button(title_frame, text="➕ New Booking", command=self.add_booking,
                           font=('Arial', 12, 'bold'), bg='#4fbdba', fg='white', 
                           padx=20, pady=8, cursor='hand2', relief='flat')
        add_btn.pack(side='right')
        
        # Bookings list with enhanced design
        list_frame = tk.Frame(self.content_frame, bg='#16213e', relief='raised', bd=2)
        list_frame.pack(fill='both', expand=True)
        
        # Header
        header = tk.Frame(list_frame, bg='#4fbdba', height=5)
        header.pack(fill='x')
        
        # Treeview with custom styling
        columns = ('Booking ID', 'Customer', 'Destination', 'Date', 'Travelers', 'Price', 'Status')
        tree = ttk.Treeview(list_frame, columns=columns, show='headings', 
                           style="Booking.Treeview", height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # Add bookings
        for booking in self.bookings:
            tree.insert('', 'end', values=(
                booking.get('booking_id', ''),
                booking.get('customer_name', ''),
                booking.get('destination_name', ''),
                booking.get('booking_date', ''),
                booking.get('travelers', 0),
                f"${booking.get('total_price', 0):,.2f}",
                booking.get('status', 'Pending')
            ))
        
        tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Buttons frame with enhanced styling
        btn_frame = tk.Frame(list_frame, bg='#16213e')
        btn_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(btn_frame, text="✏️ Edit", command=lambda: self.edit_booking(tree),
                 font=('Arial', 10, 'bold'), bg='#7ec8e3', fg='white', 
                 padx=15, pady=5, cursor='hand2').pack(side='left', padx=5)
        tk.Button(btn_frame, text="❌ Cancel", command=lambda: self.cancel_booking(tree),
                 font=('Arial', 10, 'bold'), bg='#e74c3c', fg='white', 
                 padx=15, pady=5, cursor='hand2').pack(side='left', padx=5)
        tk.Button(btn_frame, text="✅ Confirm", command=lambda: self.confirm_booking(tree),
                 font=('Arial', 10, 'bold'), bg='#27ae60', fg='white', 
                 padx=15, pady=5, cursor='hand2').pack(side='left', padx=5)
    
    def add_booking(self):
        """Add new booking dialog"""
        if not self.customers or not self.destinations:
            messagebox.showwarning("Warning", "Please add customers and destinations first")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("New Booking")
        dialog.geometry("600x500")
        dialog.configure(bg='#1a1a2e')
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Dialog header
        header = tk.Frame(dialog, bg='#4fbdba', height=50)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="Create New Booking", font=('Arial', 16, 'bold'), 
                bg='#4fbdba', fg='white').pack(expand=True)
        
        # Form container
        form_frame = tk.Frame(dialog, bg='#16213e')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Customer selection
        tk.Label(form_frame, text="Customer:", font=('Arial', 12, 'bold'), 
                bg='#16213e', fg='white').grid(row=0, column=0, sticky='w', padx=10, pady=8)
        customer_var = tk.StringVar()
        customer_combo = ttk.Combobox(form_frame, textvariable=customer_var, state='readonly', 
                                      width=35, font=('Arial', 10))
        customer_combo['values'] = [f"{c['id']} - {c['name']}" for c in self.customers]
        customer_combo.grid(row=0, column=1, padx=10, pady=8)
        
        # Destination selection
        tk.Label(form_frame, text="Destination:", font=('Arial', 12, 'bold'), 
                bg='#16213e', fg='white').grid(row=1, column=0, sticky='w', padx=10, pady=8)
        dest_var = tk.StringVar()
        dest_combo = ttk.Combobox(form_frame, textvariable=dest_var, state='readonly', 
                                  width=35, font=('Arial', 10))
        dest_combo['values'] = [f"{d['id']} - {d['name']} (${d['price']})" for d in self.destinations]
        dest_combo.grid(row=1, column=1, padx=10, pady=8)
        
        # Number of travelers
        tk.Label(form_frame, text="Travelers:", font=('Arial', 12, 'bold'), 
                bg='#16213e', fg='white').grid(row=2, column=0, sticky='w', padx=10, pady=8)
        travelers_entry = tk.Entry(form_frame, font=('Arial', 12), width=35, 
                                  bg='#0f3460', fg='white', insertbackground='white')
        travelers_entry.grid(row=2, column=1, padx=10, pady=8)
        
        # Travel date
        tk.Label(form_frame, text="Travel Date:", font=('Arial', 12, 'bold'), 
                bg='#16213e', fg='white').grid(row=3, column=0, sticky='w', padx=10, pady=8)
        date_entry = tk.Entry(form_frame, font=('Arial', 12), width=35, 
                             bg='#0f3460', fg='white', insertbackground='white')
        date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        date_entry.grid(row=3, column=1, padx=10, pady=8)
        
        # Special requests
        tk.Label(form_frame, text="Special Requests:", font=('Arial', 12, 'bold'), 
                bg='#16213e', fg='white').grid(row=4, column=0, sticky='nw', padx=10, pady=8)
        requests_text = scrolledtext.ScrolledText(form_frame, width=35, height=5, 
                                                 bg='#0f3460', fg='white', 
                                                 font=('Arial', 10))
        requests_text.grid(row=4, column=1, padx=10, pady=8)
        
        def calculate_price():
            try:
                if dest_var.get() and travelers_entry.get():
                    dest_id = dest_var.get().split(' - ')[0]
                    dest = next((d for d in self.destinations if d['id'] == dest_id), None)
                    travelers = int(travelers_entry.get())
                    if dest:
                        price = dest['price'] * travelers
                        price_label.config(text=f"💰 Total Price: ${price:,.2f}")
            except:
                price_label.config(text="💰 Total Price: $0.00")
        
        # Price display
        price_label = tk.Label(form_frame, text="💰 Total Price: $0.00", 
                              font=('Arial', 14, 'bold'), bg='#16213e', fg='#4fbdba')
        price_label.grid(row=5, column=0, columnspan=2, pady=10)
        
        # Bind calculate price
        dest_combo.bind('<<ComboboxSelected>>', lambda e: calculate_price())
        travelers_entry.bind('<KeyRelease>', lambda e: calculate_price())
        
        def save_booking():
            try:
                # Validate required fields
                if not customer_var.get() or not dest_var.get() or not travelers_entry.get():
                    messagebox.showwarning("Warning", "Please fill all required fields")
                    return
                
                # Get values
                cust_id = customer_var.get().split(' - ')[0]
                dest_id = dest_var.get().split(' - ')[0]
                customer = next((c for c in self.customers if c['id'] == cust_id), None)
                destination = next((d for d in self.destinations if d['id'] == dest_id), None)
                travelers = int(travelers_entry.get())
                
                # Validate travelers
                if travelers <= 0:
                    messagebox.showerror("Error", "Number of travelers must be greater than 0")
                    return
                
                # Generate booking ID
                booking_id = f"B{len(self.bookings) + 1:03d}"
                
                # Calculate total price
                total_price = destination['price'] * travelers
                
                # Create new booking
                new_booking = {
                    'booking_id': booking_id,
                    'customer_id': cust_id,
                    'customer_name': customer['name'],
                    'destination_id': dest_id,
                    'destination_name': destination['name'],
                    'booking_date': date_entry.get(),
                    'travelers': travelers,
                    'total_price': total_price,
                    'special_requests': requests_text.get('1.0', tk.END).strip(),
                    'status': 'Pending'
                }
                
                # Add to list and save
                self.bookings.append(new_booking)
                self.save_data()
                
                # Show success message
                messagebox.showinfo("Success", "Booking created successfully!")
                
                # Close dialog and refresh view
                dialog.destroy()
                self.show_bookings()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to create booking: {str(e)}")
        
        # Create booking button
        create_btn = tk.Button(form_frame, text="✈️ Create Booking", command=save_booking,
                             font=('Arial', 12, 'bold'), bg='#4fbdba', fg='white', 
                             padx=20, pady=10, cursor='hand2')
        create_btn.grid(row=6, column=0, columnspan=2, pady=20)
    
    def edit_booking(self, tree):
        """Edit selected booking"""
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a booking to edit")
            return
        
        item = tree.item(selected[0])
        booking_id = item['values'][0]
        booking = next((b for b in self.bookings if b['booking_id'] == booking_id), None)
        
        if not booking:
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Booking")
        dialog.geometry("600x500")
        dialog.configure(bg='#1a1a2e')
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Dialog header
        header = tk.Frame(dialog, bg='#7ec8e3', height=50)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="Edit Booking", font=('Arial', 16, 'bold'), 
                bg='#7ec8e3', fg='white').pack(expand=True)
        
        # Form container
        form_frame = tk.Frame(dialog, bg='#16213e')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Travelers
        tk.Label(form_frame, text="Travelers:", font=('Arial', 12, 'bold'), 
                bg='#16213e', fg='white').grid(row=0, column=0, sticky='w', padx=10, pady=8)
        travelers_entry = tk.Entry(form_frame, font=('Arial', 12), width=35, 
                                  bg='#0f3460', fg='white', insertbackground='white')
        travelers_entry.insert(0, str(booking['travelers']))
        travelers_entry.grid(row=0, column=1, padx=10, pady=8)
        
        # Travel date
        tk.Label(form_frame, text="Travel Date:", font=('Arial', 12, 'bold'), 
                bg='#16213e', fg='white').grid(row=1, column=0, sticky='w', padx=10, pady=8)
        date_entry = tk.Entry(form_frame, font=('Arial', 12), width=35, 
                             bg='#0f3460', fg='white', insertbackground='white')
        date_entry.insert(0, booking['booking_date'])
        date_entry.grid(row=1, column=1, padx=10, pady=8)
        
        # Special requests
        tk.Label(form_frame, text="Special Requests:", font=('Arial', 12, 'bold'), 
                bg='#16213e', fg='white').grid(row=2, column=0, sticky='nw', padx=10, pady=8)
        requests_text = scrolledtext.ScrolledText(form_frame, width=35, height=5, 
                                                 bg='#0f3460', fg='white', 
                                                 font=('Arial', 10))
        requests_text.insert('1.0', booking.get('special_requests', ''))
        requests_text.grid(row=2, column=1, padx=10, pady=8)
        
        # Status
        tk.Label(form_frame, text="Status:", font=('Arial', 12, 'bold'), 
                bg='#16213e', fg='white').grid(row=3, column=0, sticky='w', padx=10, pady=8)
        status_var = tk.StringVar(value=booking['status'])
        status_combo = ttk.Combobox(form_frame, textvariable=status_var, state='readonly', 
                                    width=35, font=('Arial', 10))
        status_combo['values'] = ['Pending', 'Confirmed', 'Cancelled', 'Completed']
        status_combo.grid(row=3, column=1, padx=10, pady=8)
        
        def update_booking():
            try:
                # Get values
                travelers = int(travelers_entry.get())
                booking_date = date_entry.get().strip()
                special_requests = requests_text.get('1.0', tk.END).strip()
                status = status_var.get()
                
                # Validate travelers
                if travelers <= 0:
                    messagebox.showerror("Error", "Number of travelers must be greater than 0")
                    return
                
                # Update booking
                booking['travelers'] = travelers
                booking['booking_date'] = booking_date
                booking['special_requests'] = special_requests
                booking['status'] = status
                
                # Recalculate price
                dest = next((d for d in self.destinations if d['id'] == booking['destination_id']), None)
                if dest:
                    booking['total_price'] = dest['price'] * booking['travelers']
                
                # Save changes
                self.save_data()
                
                # Show success message
                messagebox.showinfo("Success", "Booking updated successfully!")
                
                # Close dialog and refresh view
                dialog.destroy()
                self.show_bookings()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update booking: {str(e)}")
        
        # Update button
        update_btn = tk.Button(form_frame, text="💾 Update Booking", command=update_booking,
                             font=('Arial', 12, 'bold'), bg='#7ec8e3', fg='white', 
                             padx=20, pady=10, cursor='hand2')
        update_btn.grid(row=4, column=0, columnspan=2, pady=20)
    
    def cancel_booking(self, tree):
        """Cancel selected booking"""
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a booking to cancel")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to cancel this booking?"):
            item = tree.item(selected[0])
            booking_id = item['values'][0]
            booking = next((b for b in self.bookings if b['booking_id'] == booking_id), None)
            
            if booking:
                booking['status'] = 'Cancelled'
                self.save_data()
                messagebox.showinfo("Success", "Booking cancelled successfully!")
                self.show_bookings()
    
    def confirm_booking(self, tree):
        """Confirm selected booking"""
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a booking to confirm")
            return
        
        item = tree.item(selected[0])
        booking_id = item['values'][0]
        booking = next((b for b in self.bookings if b['booking_id'] == booking_id), None)
        
        if booking:
            booking['status'] = 'Confirmed'
            self.save_data()
            messagebox.showinfo("Success", "Booking confirmed successfully!")
            self.show_bookings()
    
    def show_reports(self):
        """Display reports and analytics"""
        self.clear_content()
        
        # Title section
        title_frame = tk.Frame(self.content_frame, bg='#1a1a2e')
        title_frame.pack(fill='x', pady=10)
        
        tk.Label(title_frame, text="📈 Reports & Analytics", 
                font=('Arial', 24, 'bold'), bg='#1a1a2e', fg='#00d2ff').pack()
        
        # Report cards
        reports_frame = tk.Frame(self.content_frame, bg='#1a1a2e')
        reports_frame.pack(fill='both', expand=True)
        
        # Popular destinations
        popular_frame = tk.LabelFrame(reports_frame, text="🏆 Popular Destinations", 
                                    font=('Arial', 16, 'bold'), bg='#16213e', 
                                    fg='white', bd=2, relief='groove')
        popular_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Count bookings per destination
        dest_counts = defaultdict(int)
        for booking in self.bookings:
            if booking['status'] in ['Confirmed', 'Completed']:
                dest_counts[booking['destination_name']] += 1
        
        # Sort by popularity
        popular_dests = sorted(dest_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        
        for i, (dest, count) in enumerate(popular_dests):
            dest_card = tk.Frame(popular_frame, bg='#0f3460', relief='raised', bd=1)
            dest_card.pack(fill='x', padx=20, pady=5)
            
            tk.Label(dest_card, text=f"{i+1}. {dest}", 
                    font=('Arial', 12, 'bold'), bg='#0f3460', fg='white').pack(side='left', padx=10, pady=5)
            tk.Label(dest_card, text=f"{count} bookings", 
                    font=('Arial', 12), bg='#0f3460', fg='#4fbdba').pack(side='right', padx=10, pady=5)
        
        # Revenue by month
        revenue_frame = tk.LabelFrame(reports_frame, text="💰 Monthly Revenue", 
                                    font=('Arial', 16, 'bold'), bg='#16213e', 
                                    fg='white', bd=2, relief='groove')
        revenue_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Calculate monthly revenue
        monthly_revenue = defaultdict(float)
        for booking in self.bookings:
            if booking['status'] in ['Confirmed', 'Completed']:
                try:
                    month = datetime.strptime(booking['booking_date'], '%Y-%m-%d').strftime('%Y-%m')
                    monthly_revenue[month] += booking['total_price']
                except:
                    pass
        
        # Display monthly revenue
        for month, revenue in sorted(monthly_revenue.items(), reverse=True)[:6]:
            rev_card = tk.Frame(revenue_frame, bg='#0f3460', relief='raised', bd=1)
            rev_card.pack(fill='x', padx=20, pady=5)
            
            tk.Label(rev_card, text=month, 
                    font=('Arial', 12, 'bold'), bg='#0f3460', fg='white').pack(side='left', padx=10, pady=5)
            tk.Label(rev_card, text=f"${revenue:,.2f}", 
                    font=('Arial', 12), bg='#0f3460', fg='#4fbdba').pack(side='right', padx=10, pady=5)
        
        # Customer statistics
        customer_frame = tk.LabelFrame(reports_frame, text="👥 Customer Statistics", 
                                     font=('Arial', 16, 'bold'), bg='#16213e', 
                                     fg='white', bd=2, relief='groove')
        customer_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Calculate customer stats
        total_customers = len(self.customers)
        active_customers = len(set(b['customer_id'] for b in self.bookings if b['status'] in ['Confirmed', 'Completed']))
        avg_bookings = len(self.bookings) / total_customers if total_customers > 0 else 0
        
        stats = [
            ("Total Customers", total_customers, '#4fbdba'),
            ("Active Customers", active_customers, '#7ec8e3'),
            ("Avg Bookings/Customer", f"{avg_bookings:.1f}", '#9b59b6')
        ]
        
        for stat, value, color in stats:
            stat_card = tk.Frame(customer_frame, bg='#0f3460', relief='raised', bd=1)
            stat_card.pack(fill='x', padx=20, pady=5)
            
            tk.Label(stat_card, text=stat, 
                    font=('Arial', 12, 'bold'), bg='#0f3460', fg='white').pack(side='left', padx=10, pady=5)
            tk.Label(stat_card, text=str(value), 
                    font=('Arial', 12), bg='#0f3460', fg=color).pack(side='right', padx=10, pady=5)
    
    def show_search(self):
        """Display search functionality"""
        self.clear_content()
        
        # Title section
        title_frame = tk.Frame(self.content_frame, bg='#1a1a2e')
        title_frame.pack(fill='x', pady=10)
        
        tk.Label(title_frame, text="🔍 Search", 
                font=('Arial', 24, 'bold'), bg='#1a1a2e', fg='#00d2ff').pack()
        
        # Search frame
        search_frame = tk.Frame(self.content_frame, bg='#16213e', relief='raised', bd=2)
        search_frame.pack(fill='both', expand=True)
        
        # Search options with enhanced design
        options_frame = tk.Frame(search_frame, bg='#16213e')
        options_frame.pack(fill='x', padx=20, pady=20)
        
        # Search type selection
        type_frame = tk.Frame(options_frame, bg='#0f3460', relief='raised', bd=1)
        type_frame.pack(fill='x', pady=10)
        
        tk.Label(type_frame, text="Search Type:", font=('Arial', 12, 'bold'), 
                bg='#0f3460', fg='white').pack(side='left', padx=10, pady=5)
        
        search_type = tk.StringVar(value="Destinations")
        ttk.Radiobutton(type_frame, text="Destinations", variable=search_type, 
                       value="Destinations").pack(side='left', padx=10)
        ttk.Radiobutton(type_frame, text="Customers", variable=search_type, 
                       value="Customers").pack(side='left', padx=10)
        ttk.Radiobutton(type_frame, text="Bookings", variable=search_type, 
                       value="Bookings").pack(side='left', padx=10)
        
        # Search input
        input_frame = tk.Frame(options_frame, bg='#0f3460', relief='raised', bd=1)
        input_frame.pack(fill='x', pady=10)
        
        tk.Label(input_frame, text="Search Term:", font=('Arial', 12, 'bold'), 
                bg='#0f3460', fg='white').pack(side='left', padx=10, pady=5)
        search_entry = tk.Entry(input_frame, font=('Arial', 12), width=40, 
                              bg='#16213e', fg='white', insertbackground='white')
        search_entry.pack(side='left', padx=10, pady=5, fill='x', expand=True)
        
        # Search button
        search_btn = tk.Button(input_frame, text="🔍 Search", command=lambda: perform_search(),
                             font=('Arial', 12, 'bold'), bg='#4fbdba', fg='white', 
                             padx=20, pady=5, cursor='hand2')
        search_btn.pack(side='right', padx=10, pady=5)
        
        # Results frame
        results_frame = tk.Frame(search_frame, bg='#16213e')
        results_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        def perform_search():
            # Clear previous results
            for widget in results_frame.winfo_children():
                widget.destroy()
            
            term = search_entry.get().lower()
            if not term:
                return
            
            if search_type.get() == "Destinations":
                columns = ('ID', 'Name', 'Location', 'Price', 'Rating')
                tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=15)
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=180)
                
                for dest in self.destinations:
                    if (term in dest['name'].lower() or 
                        term in dest['location'].lower() or
                        term in dest['description'].lower()):
                        tree.insert('', 'end', values=(
                            dest['id'],
                            dest['name'],
                            dest['location'],
                            f"${dest['price']:,.2f}",
                            f"⭐ {dest['rating']}"
                        ))
                
                tree.pack(fill='both', expand=True)
            
            elif search_type.get() == "Customers":
                columns = ('ID', 'Name', 'Email', 'Phone')
                tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=15)
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=200)
                
                for customer in self.customers:
                    if (term in customer['name'].lower() or 
                        term in customer['email'].lower() or
                        term in customer['phone'].lower()):
                        tree.insert('', 'end', values=(
                            customer['id'],
                            customer['name'],
                            customer['email'],
                            customer['phone']
                        ))
                
                tree.pack(fill='both', expand=True)
            
            elif search_type.get() == "Bookings":
                columns = ('Booking ID', 'Customer', 'Destination', 'Date', 'Status')
                tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=15)
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=180)
                
                for booking in self.bookings:
                    if (term in booking['booking_id'].lower() or 
                        term in booking['customer_name'].lower() or
                        term in booking['destination_name'].lower()):
                        tree.insert('', 'end', values=(
                            booking['booking_id'],
                            booking['customer_name'],
                            booking['destination_name'],
                            booking['booking_date'],
                            booking['status']
                        ))
                
                tree.pack(fill='both', expand=True)
        
        # Bind Enter key
        search_entry.bind('<Return>', lambda e: perform_search())
    
    def clear_content(self):
        """Clear content frame"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()

def main():
    root = tk.Tk()
    app = TourismManagementSystem(root)
    root.mainloop()

if __name__ == "__main__":
    main()