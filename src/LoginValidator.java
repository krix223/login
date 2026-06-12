import java.util.Scanner;

public class LoginValidator {

    public static boolean validateUsername(String username) {
        return username.length() >= 5;
    }

    public static boolean validatePassword(String password) {
        return password.length() >= 8;
    }

    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            boolean isLoggedIn = false;

            while (!isLoggedIn) {
                System.out.print("Username: ");
                String username = input.nextLine();

                System.out.print("Password: ");
                String password = input.nextLine();

                boolean valid = true;

                if (!validateUsername(username)) {
                    System.out.println("Username min 5 chars");
                    valid = false;
                }

                if (!validatePassword(password)) {
                    System.out.println("Password min 8 chars");
                    valid = false;
                }

                if (valid) {
                    System.out.println("pass");
                    isLoggedIn = true;
                } else {
                    System.out.println("fail");
                }
            }
        }
    }
}