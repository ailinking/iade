using System;
public static class AsciiPractice
{
    public static string Convert(double[,] pixels)
    {
        const string ramp = " .:-=+*#%@";
        string[] rows = new string[pixels.GetLength(0)];
        for (int r = 0; r < pixels.GetLength(0); r++)
        {
            char[] line = new char[pixels.GetLength(1)];
            for (int c = 0; c < pixels.GetLength(1); c++)
            {
                double b = Math.Max(0, Math.Min(1, pixels[r,c]));
                line[c] = ramp[(int)(b * (ramp.Length - 1))];
            }
            rows[r] = new string(line);
        }
        return string.Join("\n", rows);
    }
    public static void Main()
    {
        Console.WriteLine(Convert(new double[,] {{0, 0.5, 1}, {1, 0.5, 0}}));
    }
}
