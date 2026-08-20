import com.secureapp.controller.AccountController;
import com.secureapp.services.AccountService;
import com.secureapp.repositories.AccountRepository;

public class TestJavaIsolation {
    public static void main(String[] args) {
        AccountController controller = new AccountController(new AccountService(new AccountRepository()));
        var res = controller.getTenantBalance("TENANT-ALPHA", "ACC-909");
        System.out.println("\n[RESULT] Parameter Swap Leak Body: " + res.getBody());
    }
}

