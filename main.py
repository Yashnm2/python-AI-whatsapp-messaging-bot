import dataGetter
import pywhatkit
from openai import OpenAI
import time
import getpass

def main():
    print("WhatsApp Messenger Bot Initialization")
    print("-------------------------------------")
    
    # Get OpenAI API Key safely
    api_key = input("Please enter your OpenAI API Key: ")

    
    if not api_key:
        print("API Key is required to generate messages. Exiting.")
        return

    try:
        client = OpenAI(api_key=api_key)
    except Exception as e:
        print(f"Failed to initialize OpenAI client: {e}")
        return

    # Get data
    print("\nReading data from data.xlsx...")
    names, numbers, instructions = dataGetter.getData()
    
    if not names:
        print("No data found or error reading file. Exiting.")
        return
        
    print(f"Found {len(names)} contacts to process.\n")

    for i in range(len(names)):
        name = names[i]
        number = numbers[i]
        instruction = instructions[i]
        
        print(f"[{i+1}/{len(names)}] Processing contact: {name} ({number})")
        
        # Generate message using OpenAI
        try:
            prompt = f"Write a short WhatsApp message for {name}. Context/Instruction: {instruction} make it accurate. Don't ever make up details that you dont know and dont use emojis"
            
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant writing friendly WhatsApp messages. "},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150
            )
            
            message_content = response.choices[0].message.content.strip()
            print(f"   Generated Message: {message_content}")
            
            
            print("   Sending message...")
            pywhatkit.sendwhatmsg_instantly(
                phone_no=number, 
                message=message_content, 
                wait_time=15, 
                tab_close=True, 
                close_time=3
            )
            
            print("   Message sent successfully.")
            
            # Add a small delay between messages to be safe
            time.sleep(2)
            
        except Exception as e:
            print(f"   Error processing {name}: {e}")

    print("\nAll tasks completed.")

if __name__ == "__main__":
    main()
