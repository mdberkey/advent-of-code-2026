Map<String, String[]> locMap = new HashMap<>();
Map<String, Point> memo = new HashMap<>();

void main() throws IOException{
    for(String line : Files.readAllLines(Path.of("7/input"))) {
        String[] words = line.split(" ");
        locMap.put(words[0], Arrays.copyOfRange(words, 2, words.length));
    }
    IO.println(getCoord("SHOVEL"));
}

record Point(int x, int y) {
    static Point parse(String s) {
        String[] parts = s.split(",");
        return new Point(Integer.parseInt(parts[0]), Integer.parseInt(parts[1]));
    }

    Point plus(Point p) { return new Point(x + p.x, y + p.y); }
    
    Point mid(Point p) { return new Point((x + p.x) / 2, (y + p.y) / 2); }

    @Override
    public String toString() { return x + "," + y; }
}

Point getCoord(String name) {
    if(memo.containsKey(name)) {
        return memo.get(name);
    } 
    String[] inst = locMap.get(name);
    Point p;

    if(inst[0].equals("at")) {
        p = Point.parse(inst[1]);
    } else if(inst[1].equals("from")) {
        p = getCoord(inst[2]).plus(Point.parse(inst[0]));
    } else {
        p = getCoord(inst[1]).mid(getCoord(inst[3]));
    }
    memo.put(name, p);
    return p;
}
