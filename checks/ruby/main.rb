# Ruby integers are arbitrary precision. Register zero is reserved.
def verify(path)
  values = [0]
  counts = Hash.new(0)
  File.foreach(path) do |line|
    op, a, b = line.split.map { |s| Integer(s) }
    case op
    when 0 then values << a
    when 1 then values << values.fetch(a) + values.fetch(b)
    when 2 then values << values.fetch(a) * values.fetch(b)
    else
      raise "Invalid operation or mismatch" unless op < 0 && values.fetch(a) == values.fetch(b)
      counts[-op] += 1
    end
  end
  raise "Empty" if counts.empty?
  counts.sort.each { |id, count| puts "#{id} #{count}" }
end
verify(ARGV.fetch(0))
