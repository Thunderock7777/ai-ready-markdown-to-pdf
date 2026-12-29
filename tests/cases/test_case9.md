Here is the same simple program—adding two numbers and printing the result—written in **C**, **C++**, **Java**, and represented as a **Mermaid** flowchart.

### C
```c {trusted=true}
#include <stdio.h>

int main() {
    int a = 5, b = 3;
    int sum = a + b;
    printf("Sum: %d\n", sum);
    return 0;
}
```

### C++
```cpp {trusted=true}
#include <iostream>

int main() {
    int a = 5, b = 3;
    int sum = a + b;
    std::cout << "Sum: " << sum << std::endl;
    return 0;
}
```

### Java
```java {trusted=true}
public class Main {
    public static void main(String[] args) {
        int a = 5, b = 3;
        int sum = a + b;
        System.out.println("Sum: " + sum);
    }
}
```

### Mermaid
```mermaid {trusted=true}
flowchart TD
    A([Start]) --> B[Set a = 5, b = 3]
    B --> C[sum = a + b]
    C --> D[/Print sum/]
    D --> E([End])
```