public class BinarySearchExample {
    public static void main(String[] args) {

        // Data sudah diurutkan (syarat Binary Search)
        int[] data = {5, 10, 25, 70, 80, 90};
        int cari = 25;

        int low = 0;
        int high = data.length - 1;
        int iterasi = 0;
        boolean ditemukan = false;

        while (low <= high) {
            iterasi++;
            int mid = (low + high) / 2;

            if (data[mid] == cari) {
                System.out.println("Data " + cari + " ditemukan pada indeks ke-" + mid);
                ditemukan = true;
                break;
            } else if (data[mid] < cari) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }

        if (!ditemukan) {
            System.out.println("Data tidak ditemukan");
        }

        System.out.println("Jumlah iterasi: " + iterasi);
    }
}