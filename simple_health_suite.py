import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import random
import math

class HealthAISuite(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Health & AI Tools Suite")
        self.geometry("500x400")
        self.configure(bg='#f0f0f0')
        
        # Create main frame
        main_frame = ttk.Frame(self)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        title_label = ttk.Label(main_frame, text="Health & AI Tools Suite", 
                               font=('Arial', 18, 'bold'))
        title_label.pack(pady=(0, 30))
        
        # Description
        desc_label = ttk.Label(main_frame, 
                              text="Choose an application to open:",
                              font=('Arial', 12))
        desc_label.pack(pady=(0, 20))
        
        # Buttons frame
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(expand=True)
        
        # App buttons (simplified versions)
        self.create_app_button(buttons_frame, "Fitness Calculator", 
                              "Calculate calories from steps (basic formula)", 
                              self.open_fitness_calculator)
        
        self.create_app_button(buttons_frame, "BMI Calculator", 
                              "Calculate BMI and health category", 
                              self.open_bmi_calculator)
        
        self.create_app_button(buttons_frame, "Health Tips", 
                              "Get personalized health recommendations", 
                              self.open_health_tips)
        
        self.create_app_button(buttons_frame, "Basic Text Analyzer", 
                              "Simple text sentiment analysis", 
                              self.open_text_analyzer)
        
        # Exit button
        exit_frame = ttk.Frame(main_frame)
        exit_frame.pack(side='bottom', pady=(20, 0))
        
        ttk.Button(exit_frame, text="Exit", command=self.quit).pack()
    
    def create_app_button(self, parent, title, description, command):
        # Create frame for each app
        app_frame = ttk.LabelFrame(parent, text=title, padding=15)
        app_frame.pack(fill='x', pady=10)
        
        # Description
        ttk.Label(app_frame, text=description, font=('Arial', 10)).pack(anchor='w')
        
        # Launch button
        ttk.Button(app_frame, text="Launch", command=command).pack(anchor='e', pady=(5, 0))
    
    def open_fitness_calculator(self):
        FitnessCalculatorApp()
    
    def open_bmi_calculator(self):
        BMICalculatorApp()
    
    def open_health_tips(self):
        HealthTipsApp()
    
    def open_text_analyzer(self):
        TextAnalyzerApp()

# Simplified Fitness Calculator
class FitnessCalculatorApp(tk.Toplevel):
    def __init__(self):
        super().__init__()
        self.title("Fitness Calculator")
        self.geometry("400x400")
        
        tk.Label(self, text="Fitness Calculator", font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Steps input
        tk.Label(self, text="Steps taken:").pack(pady=5)
        self.entry_steps = tk.Entry(self)
        self.entry_steps.pack(pady=5)
        
        # Weight input
        tk.Label(self, text="Your weight (kg):").pack(pady=5)
        self.entry_weight = tk.Entry(self)
        self.entry_weight.pack(pady=5)
        
        # Activity level
        tk.Label(self, text="Activity Level:").pack(pady=5)
        self.activity_var = tk.StringVar(value="Medium")
        ttk.Combobox(self, textvariable=self.activity_var, 
                    values=["Low", "Medium", "High", "Very High"]).pack(pady=5)
        
        tk.Button(self, text="Calculate", command=self.calculate).pack(pady=10)
        
        self.result_text = scrolledtext.ScrolledText(self, width=50, height=10)
        self.result_text.pack(pady=10, padx=10, fill='both', expand=True)
    
    def calculate(self):
        try:
            steps = float(self.entry_steps.get())
            weight = float(self.entry_weight.get())
            activity = self.activity_var.get()
            
            # Simple calorie calculation
            calories_per_step = 0.04 * (weight / 70)  # Adjust for weight
            step_calories = steps * calories_per_step
            
            # Activity multiplier
            multipliers = {"Low": 1.0, "Medium": 1.2, "High": 1.5, "Very High": 2.0}
            total_calories = step_calories * multipliers[activity]
            
            # Distance estimation
            distance_km = steps * 0.0008
            
            result = f"Fitness Analysis Results:\n"
            result += f"=" * 30 + "\n"
            result += f"Steps: {steps:,.0f}\n"
            result += f"Distance: {distance_km:.2f} km\n"
            result += f"Estimated calories burned: {total_calories:.1f}\n"
            result += f"Activity level: {activity}\n\n"
            
            # Health recommendations
            if steps < 5000:
                result += "Try to increase your daily steps for better health!\n"
            elif steps < 10000:
                result += "Good activity level! Try to reach 10,000 steps.\n"
            else:
                result += "Excellent! You're very active!\n"
            
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, result)
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")

# BMI Calculator
class BMICalculatorApp(tk.Toplevel):
    def __init__(self):
        super().__init__()
        self.title("BMI Calculator")
        self.geometry("400x350")
        
        tk.Label(self, text="BMI Calculator", font=('Arial', 14, 'bold')).pack(pady=10)
        
        tk.Label(self, text="Weight (kg):").pack(pady=5)
        self.entry_weight = tk.Entry(self)
        self.entry_weight.pack(pady=5)
        
        tk.Label(self, text="Height (cm):").pack(pady=5)
        self.entry_height = tk.Entry(self)
        self.entry_height.pack(pady=5)
        
        tk.Button(self, text="Calculate BMI", command=self.calculate_bmi).pack(pady=10)
        
        self.result_text = scrolledtext.ScrolledText(self, width=50, height=10)
        self.result_text.pack(pady=10, padx=10, fill='both', expand=True)
    
    def calculate_bmi(self):
        try:
            weight = float(self.entry_weight.get())
            height_cm = float(self.entry_height.get())
            height_m = height_cm / 100
            
            if weight <= 0 or height_cm <= 0:
                messagebox.showerror("Error", "Please enter positive values")
                return
            
            bmi = weight / (height_m ** 2)
            category = self.get_bmi_category(bmi)
            
            result = f"BMI Analysis Results:\n"
            result += f"=" * 25 + "\n"
            result += f"Weight: {weight} kg\n"
            result += f"Height: {height_cm} cm\n"
            result += f"BMI: {bmi:.2f}\n"
            result += f"Category: {category}\n\n"
            
            # Health advice
            if bmi < 18.5:
                result += "You may want to consider healthy weight gain.\n"
                result += "Consult a healthcare provider for guidance.\n"
            elif bmi < 25:
                result += "Great! You have a healthy weight.\n"
                result += "Keep up the good lifestyle habits!\n"
            elif bmi < 30:
                result += "Consider adopting healthier eating habits\n"
                result += "and increasing physical activity.\n"
            else:
                result += "Please consult a healthcare provider\n"
                result += "for personalized advice and support.\n"
            
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, result)
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
    
    def get_bmi_category(self, bmi):
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal weight"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"

# Health Tips App
class HealthTipsApp(tk.Toplevel):
    def __init__(self):
        super().__init__()
        self.title("Health Tips & Recommendations")
        self.geometry("500x500")
        
        tk.Label(self, text="Health Tips Generator", font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Input frame
        input_frame = ttk.Frame(self)
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Age:").grid(row=0, column=0, padx=5)
        self.entry_age = tk.Entry(input_frame, width=10)
        self.entry_age.grid(row=0, column=1, padx=5)
        
        tk.Label(input_frame, text="Activity Level:").grid(row=0, column=2, padx=5)
        self.activity_var = tk.StringVar(value="Medium")
        ttk.Combobox(input_frame, textvariable=self.activity_var, width=10,
                    values=["Low", "Medium", "High"]).grid(row=0, column=3, padx=5)
        
        tk.Button(self, text="Get Personalized Tips", command=self.generate_tips).pack(pady=10)
        
        self.tips_text = scrolledtext.ScrolledText(self, width=60, height=20)
        self.tips_text.pack(pady=10, padx=10, fill='both', expand=True)
        
        # Load initial tips
        self.show_general_tips()
    
    def generate_tips(self):
        try:
            age = int(self.entry_age.get())
            activity = self.activity_var.get()
            
            tips = f"Personalized Health Tips:\n"
            tips += f"=" * 30 + "\n\n"
            
            # Age-based tips
            if age < 25:
                tips += "Young Adult Tips:\n"
                tips += "• Build healthy habits now for lifelong benefits\n"
                tips += "• Focus on developing a consistent exercise routine\n"
                tips += "• Ensure adequate sleep (7-9 hours)\n\n"
            elif age < 50:
                tips += "Adult Tips:\n"
                tips += "• Balance work stress with regular physical activity\n"
                tips += "• Consider strength training to maintain muscle mass\n"
                tips += "• Regular health checkups become more important\n\n"
            else:
                tips += "Senior Tips:\n"
                tips += "• Focus on balance and flexibility exercises\n"
                tips += "• Maintain social connections for mental health\n"
                tips += "• Consider calcium and vitamin D supplements\n\n"
            
            # Activity-based tips
            tips += f"Activity Level: {activity}\n"
            if activity == "Low":
                tips += "• Start with 10-minute walks daily\n"
                tips += "• Take stairs instead of elevators\n"
                tips += "• Try desk exercises if you work sitting\n\n"
            elif activity == "Medium":
                tips += "• Aim for 150 minutes of moderate exercise weekly\n"
                tips += "• Mix cardio with strength training\n"
                tips += "• Try new activities to stay motivated\n\n"
            else:
                tips += "• Great job staying active!\n"
                tips += "• Don't forget rest and recovery days\n"
                tips += "• Consider varying your workout intensity\n\n"
            
            # General tips
            tips += "General Health Tips:\n"
            tips += "• Drink 8 glasses of water daily\n"
            tips += "• Eat 5 servings of fruits and vegetables\n"
            tips += "• Limit processed foods and added sugars\n"
            tips += "• Practice stress management techniques\n"
            tips += "• Get regular health screenings\n"
            
            self.tips_text.delete(1.0, tk.END)
            self.tips_text.insert(tk.END, tips)
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid age")
    
    def show_general_tips(self):
        general_tips = """Welcome to Health Tips Generator!

Daily Health Habits:
• Start your day with a glass of water
• Take deep breaths throughout the day
• Stand and stretch every hour
• Choose stairs over elevators
• Eat colorful fruits and vegetables

Weekly Goals:
• 150 minutes of moderate exercise
• 2-3 strength training sessions
• 7-9 hours of sleep nightly
• Limit screen time before bed
• Practice mindfulness or meditation

Nutrition Tips:
• Eat breakfast within 2 hours of waking
• Include protein in every meal
• Limit sugary drinks
• Choose whole grains over refined
• Stay hydrated throughout the day

Enter your age and activity level above for personalized recommendations!"""
        
        self.tips_text.insert(tk.END, general_tips)

# Simple Text Analyzer
class TextAnalyzerApp(tk.Toplevel):
    def __init__(self):
        super().__init__()
        self.title("Text Sentiment Analyzer")
        self.geometry("500x500")
        
        tk.Label(self, text="Simple Text Analyzer", font=('Arial', 14, 'bold')).pack(pady=10)
        
        tk.Label(self, text="Enter text to analyze:").pack(pady=5)
        self.text_input = scrolledtext.ScrolledText(self, width=60, height=8)
        self.text_input.pack(pady=10, padx=10)
        
        tk.Button(self, text="Analyze Text", command=self.analyze_text).pack(pady=10)
        
        self.result_text = scrolledtext.ScrolledText(self, width=60, height=10)
        self.result_text.pack(pady=10, padx=10, fill='both', expand=True)
    
    def analyze_text(self):
        text = self.text_input.get(1.0, tk.END).strip()
        if not text:
            messagebox.showerror("Error", "Please enter some text")
            return
        
        # Simple sentiment analysis using word lists
        positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic', 
                         'happy', 'joy', 'love', 'perfect', 'best', 'awesome', 'brilliant']
        negative_words = ['bad', 'terrible', 'awful', 'horrible', 'sad', 'angry', 'hate',
                         'worst', 'disgusting', 'disappointing', 'frustrated', 'annoying']
        
        words = text.lower().split()
        word_count = len(words)
        
        positive_count = sum(1 for word in words if word in positive_words)
        negative_count = sum(1 for word in words if word in negative_words)
        
        # Calculate sentiment
        sentiment_score = positive_count - negative_count
        
        if sentiment_score > 0:
            sentiment = "Positive"
        elif sentiment_score < 0:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"
        
        result = f"Text Analysis Results:\n"
        result += f"=" * 25 + "\n"
        result += f"Total words: {word_count}\n"
        result += f"Positive words found: {positive_count}\n"
        result += f"Negative words found: {negative_count}\n"
        result += f"Sentiment score: {sentiment_score}\n"
        result += f"Overall sentiment: {sentiment}\n\n"
        
        result += f"Text preview:\n"
        result += f"'{text[:100]}{'...' if len(text) > 100 else ''}'\n\n"
        
        # Additional analysis
        result += f"Additional Analysis:\n"
        result += f"• Average word length: {sum(len(word) for word in words) / len(words):.1f} characters\n"
        result += f"• Sentences (approx): {text.count('.') + text.count('!') + text.count('?')}\n"
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, result)

def main():
    app = HealthAISuite()
    app.mainloop()

if __name__ == "__main__":
    main()