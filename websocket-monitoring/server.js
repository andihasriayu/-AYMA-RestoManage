
const WebSocket = require("ws");

const PORT = 3001;

// Membuat WebSocket Server
const wss = new WebSocket.Server({ port: PORT });

// Menyimpan data klien yang terhubung
const clients = new Map();

// Nomor urut klien
let clientCounter = 0;

// Menghasilkan timestamp zona waktu Makassar
function getTimestamp() {
    return new Date().toLocaleString("id-ID", {
        timeZone: "Asia/Makassar"
    });
}

// Mengirim pesan ke seluruh klien
function broadcast(data) {
    const message = JSON.stringify(data);

    wss.clients.forEach((client) => {
        if (client.readyState === WebSocket.OPEN) {
            client.send(message);
        }
    });
}

// Mengirim jumlah pengguna online
function broadcastOnlineCount() {
    broadcast({
        type: "online_count",
        count: wss.clients.size,
        timestamp: getTimestamp()
    });
}

// Ketika pengguna terhubung
wss.on("connection", (ws) => {

    // Membuat nama klien otomatis
    clientCounter++;

    const userId = `Klien ${String(clientCounter).padStart(2, "0")}`;

    clients.set(ws, userId);

    console.log(`${userId} terhubung.`);

    // Memberitahukan klien baru bergabung
    broadcast({
        type: "system",
        message: `${userId} bergabung ke monitoring AYMA.`,
        timestamp: getTimestamp()
    });

    // Memperbarui jumlah pengguna online
    broadcastOnlineCount();

    // Menerima pesan dari klien
    ws.on("message", (message) => {

        const text = message.toString();

        const data = {
            type: "chat",
            user: userId,
            message: text,
            timestamp: getTimestamp()
        };

        console.log(data);

        broadcast(data);
    });

    // Ketika klien terputus
    ws.on("close", () => {

        clients.delete(ws);

        console.log(`${userId} terputus.`);

        broadcast({
            type: "system",
            message: `${userId} meninggalkan monitoring AYMA.`,
            timestamp: getTimestamp()
        });

        broadcastOnlineCount();
    });

});

// Server push otomatis setiap 5 detik
setInterval(() => {

    broadcast({
        type: "automatic_update",
        message: "Monitoring AYMA RestoManage diperbarui.",
        online_users: wss.clients.size,
        timestamp: getTimestamp()
    });

    console.log("Server push otomatis dikirim.");

}, 5000);

// Menjalankan server
console.log(`WebSocket Server berjalan pada port ${PORT}`);
console.log(`WebSocket URL: ws://localhost:${PORT}`);
