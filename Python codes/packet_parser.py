def parse_packet(line):
    try:
        fields = {}
        for item in line.strip().split(","):
            k, v = item.split("=")
            fields[k] = v
        return {
            "id": int(fields["ID"]),
            "seq": int(fields["SEQ"]),
            "ts": int(fields["TS"]),
            "dist": int(fields["DIST"]),
            "status": fields["STATUS"]
        }
    except:
        return None
