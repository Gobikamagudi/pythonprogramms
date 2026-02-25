'''class gobis:
    def clg(self,mark):
        if mark>=90:
            print("A grade")
        else:
            print("B grade")
result=gobis()
result.clg(95)'''

#CELSIUS TO FAHRENHEAT
class TemperatureConverter:
    """
    A class to convert temperature from Celsius to Fahrenheit.
    """
    def __init__(self, celsius):
        """
        Constructor to initialize the temperature in Celsius.
        """
        self.celsius = celsius

    def to_fahrenheit(self):
        """
        Method to convert the stored Celsius temperature to Fahrenheit.
        Formula: F = (C * 9/5) + 32
        """
        fahrenheit = (self.celsius * 9/5) + 32
        return fahrenheit
if __name__ == "__main__":
    try:
        celsius_input = float(input("Enter temperature in Celsius: "))
        converter = TemperatureConverter(celsius_input)
        fahrenheit_output = converter.to_fahrenheit()
        print(f"{celsius_input:.2f} degrees Celsius is equal to {fahrenheit_output:.2f} degrees Fahrenheit.")
    
    except ValueError:
        print("Invalid input. Please enter a numerical value for the temperature.")



