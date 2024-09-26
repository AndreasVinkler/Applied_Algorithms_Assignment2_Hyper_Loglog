import java.io.File;
import java.io.FileNotFoundException;
import java.util.ArrayList;
import java.util.Scanner;

public class Hash{

    private int[] bits;

    public Hash() throws FileNotFoundException{

        // File appendix = new File("Appendix1.txt");

        // Scanner myScanner = new Scanner(appendix);

        this.bits = new int[32];
        String[] lines = "0x21ae4036, 0x32435171, 0xac3338cf, 0xea97b40c, 0x0e504b22, 0x9ff9a4ef, 0x111d014d, 0x934f3787, 0x6cd079bf, 0x69db5c31, 0xdf3c28ed, 0x40daf2ad, 0x82a5891c, 0x4659c7b0, 0x73dc0ca8, 0xdad3aca2, 0x00c74c7e, 0x9a2521e2, 0xf38eb6aa, 0x64711ab6, 0x5823150a, 0xd13a3a9a, 0x30a5aa04, 0x0fb9a1da, 0xef785119, 0xc9f0b067, 0x1e7dde42, 0xdda4a7b2, 0x1a1c2640, 0x297c0633, 0x744edb48, 0x19adce93".split(", ");

        int counter = 0;
        for (String string : lines) {
            String hexString = string;

        // Convert the last 8 hex characters to an unsigned 32-bit integer
            String lastEightHexDigits = hexString.substring(hexString.length() - 8);
            
            int decimalValue = Integer.parseUnsignedInt(lastEightHexDigits, 16);
            bits[counter] = decimalValue;
            counter++;
            
        }
        // myScanner.close();

    }

    public void hashMethod(int k){
        int finalNumber = 0;
        // int number = k;

        for (int i = 0; i < bits.length; i++) {
            int aNumber = bits[i];
            int bitnumber = aNumber & k;
            // System.out.println(bitnumber);
            
            int leastSignificantBit = Integer.bitCount(bitnumber)&1;

            finalNumber |= (leastSignificantBit << i);

            // System.out.println(finalNumber);

            

        }
        System.out.println(String.format("%08x", finalNumber));

    }
    
    public static void main(String[] args) throws FileNotFoundException {
        
        Scanner mySystemScanner = new Scanner(System.in);
        Hash hashFunction = new Hash();

        while (mySystemScanner.hasNextLine()){
            String hexString = mySystemScanner.nextLine().strip();
            String lastEightHexDigits = hexString.substring(hexString.length() - 8);
            int initNumber = Integer.parseUnsignedInt(lastEightHexDigits,16);
            hashFunction.hashMethod(initNumber);
            
        }

        mySystemScanner.close();

    }
}