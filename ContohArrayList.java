import java.util.ArrayList;

public class ContohArrayList {
    public static void main(String[] args) {
        // Membuat ArrayList bertipe String
        ArrayList<String> nama = new ArrayList<>();

        // Menambahkan data ke ArrayList
        nama.add("Siti");
        nama.add("Maysa");
        nama.add("Alya");

        // Menampilkan isi ArrayList
        System.out.println("Isi ArrayList: " + nama);

        // Mengakses elemen berdasarkan indeks
        System.out.println("Elemen pertama: " + nama.get(0));

        // Menghapus elemen
        nama.remove("Maysa");
        System.out.println("Setelah dihapus: " + nama);

        // Menampilkan ukuran ArrayList
        System.out.println("Jumlah elemen: " + nama.size());
    }
}
    

