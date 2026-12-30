def transmit_sequence(message):
    """Đóng gói mỗi bảy bit dữ liệu kèm một bit chẵn lẻ ở ngoài cùng bên phải."""
    bits = "".join(f"{byte:08b}" for byte in message)
    transmitted = bytearray()
    for start in range(0, len(bits), 7):
        payload = bits[start : start + 7].ljust(7, "0")
        parity = payload.count("1") % 2
        transmitted.append((int(payload, 2) << 1) | parity)
    return bytes(transmitted)


def decode_message(message):
    """Kiểm tra bit chẵn lẻ và khôi phục các byte thông điệp tám bit hoàn chỉnh."""
    if any(byte.bit_count() % 2 for byte in message):
        raise ValueError("wrong parity")
    bits = "".join(f"{byte >> 1:07b}" for byte in message)
    return bytes(
        int(bits[start : start + 8], 2) for start in range(0, len(bits) - 7, 8)
    )
