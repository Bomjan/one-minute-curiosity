public class code {
    static int recover(int a, int b, int c) {
        // Each coefficient is 1 modulo its own modulus and 0 modulo the others.
        return Math.floorMod(70 * a + 21 * b + 15 * c, 105);
    }

    public static void main(String[] args) {
        System.out.println(recover(2, 3, 2));
        for (int n = 0; n < 105; n++) {
            if (recover(n % 3, n % 5, n % 7) != n) {
                throw new AssertionError(n);
            }
        }
        System.out.println("All 105 values recovered.");
    }
}
