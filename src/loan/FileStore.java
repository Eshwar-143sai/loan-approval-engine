package loan;

import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Day 1 file handling: persists applicants and applications as CSV files in ./data. */
public class FileStore {
    private final Path applicantsFile;
    private final Path applicationsFile;

    public FileStore(String dir) {
        Path d = Paths.get(dir);
        try { Files.createDirectories(d); } catch (IOException e) { throw new UncheckedIOException(e); }
        applicantsFile = d.resolve("applicants.csv");
        applicationsFile = d.resolve("applications.csv");
    }

    public void save(Map<Integer, Applicant> applicants, Map<Integer, LoanApplication> applications) {
        try (PrintWriter w = new PrintWriter(Files.newBufferedWriter(applicantsFile))) {
            applicants.values().forEach(a -> w.println(a.toCsv()));
        } catch (IOException e) { System.out.println("Could not save applicants: " + e.getMessage()); }
        try (PrintWriter w = new PrintWriter(Files.newBufferedWriter(applicationsFile))) {
            applications.values().forEach(l -> w.println(l.toCsv()));
        } catch (IOException e) { System.out.println("Could not save applications: " + e.getMessage()); }
    }

    public void load(Map<Integer, Applicant> applicants, Map<Integer, LoanApplication> applications) {
        readLines(applicantsFile).forEach(line -> { Applicant a = Applicant.fromCsv(line); applicants.put(a.getId(), a); });
        readLines(applicationsFile).forEach(line -> { LoanApplication l = LoanApplication.fromCsv(line); applications.put(l.getId(), l); });
    }

    private List<String> readLines(Path p) {
        if (!Files.exists(p)) return List.of();
        try (BufferedReader r = Files.newBufferedReader(p)) {
            List<String> out = new ArrayList<>();
            String s;
            while ((s = r.readLine()) != null) if (!s.isBlank()) out.add(s);
            return out;
        } catch (IOException | RuntimeException e) {
            System.out.println("Could not read " + p + ": " + e.getMessage());
            return List.of();
        }
    }
}
