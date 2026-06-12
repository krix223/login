import subprocess
import random
import string

def rand_str(min_len, max_len):
    length = random.randint(min_len, max_len)
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

with open("test_results.txt", "w") as file:

    for i in range(20): 
        username = rand_str(1, 10)
        password = rand_str(1, 12)

        expected = "pass" if len(username) >= 5 and len(password) >= 8 else "fail"

        result = subprocess.run(
            ["java", "LoginValidator"],
            input=f"{username}\n{password}\n",
            capture_output=True,
            text=True
        )

        output = result.stdout.lower()

        actual = "pass" if "pass" in output else "fail"

        test_result = "pass" if expected == actual else "fail"

        log = (
            f"Test {i+1}\n"
            f"Username: {username}\n"
            f"Password: {password}\n"
            f"Expected: {expected}\n"
            f"Actual: {actual}\n"
            f"Test Result: {test_result}\n"
            f"---\n"
        )
        file.write(log)

print("Done → test_results.txt created")