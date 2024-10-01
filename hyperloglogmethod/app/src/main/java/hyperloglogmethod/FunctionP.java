package hyperloglogmethod;

public class FunctionP {
    
    public static int functionP(int input){
        int counter = 0;

        for (int i = 31; i >= 0; i--) {
            
            if ((input&(1<<i)) != 0) {
                break;
            } else {
                counter++;
            }

        }
        return counter;
        
    }

    // public static void main(String[] args) {
    //     System.out.println(FunctionP.functionP(24));
    // }


}
