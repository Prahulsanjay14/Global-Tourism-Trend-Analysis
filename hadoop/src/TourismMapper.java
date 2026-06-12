import java.io.IOException;
import org.apache.hadoop.io.LongWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Mapper;

public class TourismMapper extends Mapper<LongWritable, Text, Text, LongWritable> {

    public void map(LongWritable key, Text value, Context context)
            throws IOException, InterruptedException {

        String line = value.toString().trim();

        // Skip header
        if (line.startsWith("Country") || line.isEmpty()) return;

        String[] fields = line.split(",");

        try {
            String country = fields[0].trim();   // Country
            long arrivals = Long.parseLong(fields[3].trim()); // Tourist_Arrivals

            context.write(new Text(country), new LongWritable(arrivals));

        } catch (Exception e) {
            // skip invalid rows
        }
    }
}
