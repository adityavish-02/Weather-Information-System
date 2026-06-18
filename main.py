from weather import get_weather




def main():
    while True:
        try:
            print("=================================")
            print("   Weather Information System    ")
            print("=================================")

            print("        1. Search Weather        ")
            print("        2. Exit                  ")
            choice = int(input("      Enter your choice: "))
            if choice == 1:
                city = input("Enter city name: ")
                weather = get_weather(city)
                if weather:
                    print("\n--------------------------------")
                    print(f"City         : {weather['city']}")
                    print(f"Temperature  : {weather['temperature']}°C")
                    print(f"Feels Like   : {weather['feels_like']}°C")
                    print(f"Humidity     : {weather['humidity']}%")
                    print(f"Pressure     : {weather['pressure']} hPa")
                    print(f"Wind Speed   : {weather['wind_speed']} m/s")
                    print(f"Description  : {weather['description'].title()}")
                    print("---------------------------------")
                else:
                    print("Unable to fetch weather information. Please check the city name or your internet connection.")
            elif choice == 2:
                print("Thank you for using Weather Information System.")
                break
            else:
                print("Enter a valid choice.")
        except ValueError:
            print("Enter a number.")



if __name__ == "__main__":
    main()




    
    
        