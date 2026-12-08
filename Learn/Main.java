package Learn;

import java.util.Scanner;

class Product{
    String itemName;
    int itemId;

    void displayDetails() {
        System.out.println("Item Name: " + itemName);
        System.out.println("Item ID: " + itemId);
    }
}
class ShopItem extends Product {
    
    boolean isSold;
    private double itemPrice;
    
    void getDetails(Scanner sc){
        System.out.println("Enter name");
        itemName = sc.nextLine();

        System.out.println("Enter Id");
        itemId = sc.nextInt();

        System.out.print("Has the item been sold? (true/false): ");
        isSold = sc.nextBoolean();

        System.out.print("Enter item price: ");
        double price = sc.nextDouble();

        setItemPrice(price);
    }

    public void setItemPrice(double price){
        itemPrice = price;
    }

    public  double getItemPrice() {
        return itemPrice;
    }

    void displayDetails() {
        super.displayDetails();

        System.out.println("\n--- Shop Item Details ---");
        System.out.println("Item Name: " + itemName);
        System.out.println("Item ID: " + itemId);
        System.out.println("Sold: " + isSold);
        System.out.println("Item Price: " + getItemPrice());
    }
}

public class Main {

    void calculateTotalValue(ShopItem item1, ShopItem item2) {
        double total = item1.getItemPrice() + item2.getItemPrice();
        System.out.println("Total Price "+total);
    }
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        ShopItem item1 = new ShopItem();
        

        item1.getDetails(sc);
        item1.displayDetails();

        ShopItem item2 = new ShopItem();

        item2.getDetails(sc);
        item2.displayDetails();

        Main obj = new Main();
        obj.calculateTotalValue(item1, item2);
    }
}
