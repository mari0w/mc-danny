import net.fabricmc.loader.impl.launch.knot.Knot;
import net.fabricmc.api.EnvType;
public class Launch {
 public static void main(String[] a)throws Exception {
    var knot=new Knot(EnvType.SERVER);
    var loader=knot.init(new String[0]);
    knot.addToClassPath(java.nio.file.Path.of("classes").toAbsolutePath());
    Class.forName("Check",true,loader).getMethod("main",String[].class).invoke(null,(Object)a);
 }
}
