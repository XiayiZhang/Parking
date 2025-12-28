import java.util.Arrays;
import java.util.Comparator;

class ZmDaxiaoxie{
    
    // 忽略大小写排序
    public static String[] sortCaseInsensitive(String[] words) {
        Arrays.sort(words, String.CASE_INSENSITIVE_ORDER);
        return words;
    }
    
    // 按字符串长度排序，长度相同则按字母排序
    public static String[] sortByLengthThenAlphabet(String[] words) {
        Arrays.sort(words, new Comparator<String>() {
            @Override
            public int compare(String s1, String s2) {
                if (s1.length() != s2.length()) {
                    return s1.length() - s2.length();
                }
                return s1.compareTo(s2);
            }
        });
        return words;
    }
    
    // 使用Java 8 Lambda表达式
    public static String[] sortWithLambda(String[] words) {
        // 按长度升序，字母升序
        Arrays.sort(words, 
            Comparator.comparingInt(String::length)
                     .thenComparing(Comparator.naturalOrder()));
        return words;
    }
    
    // 反向字母顺序排序（z到a）
    public static String[] sortReverseAlphabetical(String[] words) {
        Arrays.sort(words, (s1, s2) -> s2.compareTo(s1));
        return words;
    }
    
    public static void main(String[] args) {
        String[] testWords = {"Merry", "Christmas", "day", "Day", "no","bug","lambda"};
        
        System.out.println("before" + Arrays.toString(testWords));
        
        System.out.println("\n1. care daxiaoxie");
        System.out.println(Arrays.toString(sortAlphabetically(testWords.clone())));
        
        System.out.println("\n2. no daxiaoxie");
        System.out.println(Arrays.toString(sortCaseInsensitive(testWords.clone())));
        
        System.out.println("\n3. by length, if len is same, by zimu");
        System.out.println(Arrays.toString(sortByLengthThenAlphabet(testWords.clone())));
        
        System.out.println("\n4. fanxiang");
        System.out.println(Arrays.toString(sortReverseAlphabetical(testWords.clone())));
    }
    
    private static String[] sortAlphabetically(String[] arr) {
        Arrays.sort(arr);
        return arr;
    }
}
