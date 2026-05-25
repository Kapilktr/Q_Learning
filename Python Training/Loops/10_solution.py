# '''
# Exponential Backoff:
# Implement an exponential backoff strategy that doubles the wait time between retries, starting from 1 second, but stops after 5 retries.
# '''

import time 

wait_time = 1
max_retries = 5
attempts = 0

while attempts < max_retries:
    print(f"Attempt {attempts + 1}: Waiting for {wait_time} seconds before retrying...")
    time.sleep(wait_time)
    wait_time *= 2
    attempts += 1
print("Max retries reached. Exiting.")



# input_string = "Hello Python"
# modified_string = input_string[:1] + "ee" + input_string[2:]
# print(modified_string)