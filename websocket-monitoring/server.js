
const WebSocket = require("ws");

const PORT = 3001;
const HEARTBEAT_INTERVAL = 15000;

// Membuat WebSocket Server
const wss = new WebSocket.Server({ port: PORT });

// Menyimpan data klien
const clients = new Map();

// Menyimpan anggota setiap room
const rooms = new Map([
    ["general", new Set()],
    ["kitchen", new Set()],
    ["management", new Set()]
]);

let clientCounter = 0;

// Timestamp zona waktu Makassar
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

// Mengirim pesan hanya ke anggota room
function broadcastToRoom(roomName, data) {
    const room = rooms.get(roomName);

    if (!room) return;

    const message = JSON.stringify(data);

    room.forEach((client) => {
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

// Mengirim daftar room yang tersedia
function sendRoomList(ws) {
    ws.send(JSON.stringify({
        type: "room_list",
        rooms: Array.from(rooms.keys())
    }));
}

// Menggabungkan klien ke room
function joinRoom(ws, roomName) {
    const room = rooms.get(roomName);

    if (!room) {
        ws.send(JSON.stringify({
            type: "error",
            message: "Room tidak ditemukan."
        }));
        return;
    }

    // Tidak menambahkan anggota dua kali
    if (room.has(ws)) {
        return;
    }

    room.add(ws);

    console.log(`${clients.get(ws)} bergabung ke room ${roomName}.`);

    ws.send(JSON.stringify({
        type: "room_joined",
        room: roomName,
        message: `Berhasil bergabung ke room ${roomName}.`,
        timestamp: getTimestamp()
    }));

    broadcastToRoom(roomName, {
        type: "room_system",
        room: roomName,
        message: `${clients.get(ws)} bergabung ke room.`,
        timestamp: getTimestamp()
    });
}

// Mengeluarkan klien dari room
function leaveRoom(ws, roomName) {
    const room = rooms.get(roomName);

    if (!room || !room.has(ws)) {
        return;
    }

    room.delete(ws);

    console.log(`${clients.get(ws)} meninggalkan room ${roomName}.`);

    broadcastToRoom(roomName, {
        type: "room_system",
        room: roomName,
        message: `${clients.get(ws)} meninggalkan room.`,
        timestamp: getTimestamp()
    });

    ws.send(JSON.stringify({
        type: "room_left",
        room: roomName,
        message: `Berhasil meninggalkan room ${roomName}.`,
        timestamp: getTimestamp()
    }));
}

// Menerima pesan dari klien
function handleClientMessage(ws, message) {
    let data;

    try {
        data = JSON.parse(message.toString());
    } catch {
        // Mendukung pesan teks biasa untuk kompatibilitas
        data = {
            type: "chat",
            message: message.toString(),
            room: "general"
        };
    }

    // Bergabung ke room
    if (data.type === "join_room") {
        joinRoom(ws, data.room);
        return;
    }

    // Meninggalkan room
    if (data.type === "leave_room") {
        leaveRoom(ws, data.room);
        return;
    }

    // Mengirim pesan ke room
    if (data.type === "chat") {
        const roomName = data.room || "general";

        if (!rooms.has(roomName)) {
            ws.send(JSON.stringify({
                type: "error",
                message: "Room tujuan tidak tersedia."
            }));
            return;
        }

        if (!rooms.get(roomName).has(ws)) {
            ws.send(JSON.stringify({
                type: "error",
                message: "Kamu belum bergabung ke room ini."
            }));
            return;
        }

        const chatData = {
            type: "chat",
            room: roomName,
            user: clients.get(ws),
            message: data.message,
            timestamp: getTimestamp()
        };

        console.log(chatData);

        broadcastToRoom(roomName, chatData);
    }
}

// Ketika klien terhubung
wss.on("connection", (ws) => {

    ws.isAlive = true;

    clientCounter++;

    const userId = `Klien ${String(clientCounter).padStart(2, "0")}`;

    clients.set(ws, userId);

    console.log(`${userId} terhubung.`);

    // Respons heartbeat Pong
    ws.on("pong", () => {
        ws.isAlive = true;
        console.log(`Heartbeat Pong diterima dari ${userId}.`);
    });

    // Memberitahukan klien baru
    broadcast({
        type: "system",
        message: `${userId} bergabung ke monitoring AYMA.`,
        timestamp: getTimestamp()
    });

    broadcastOnlineCount();

    // Mengirim daftar room kepada klien
    sendRoomList(ws);

    // Menerima pesan
    ws.on("message", (message) => {
        handleClientMessage(ws, message);
    });

    // Ketika klien terputus
    ws.on("close", () => {

        // Mengeluarkan klien dari seluruh room
        rooms.forEach((room, roomName) => {
            if (room.has(ws)) {
                room.delete(ws);

                broadcastToRoom(roomName, {
                    type: "room_system",
                    room: roomName,
                    message: `${userId} terputus dari room.`,
                    timestamp: getTimestamp()
                });
            }
        });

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

// HEARTBEAT PING/PONG SETIAP 15 DETIK
const heartbeatInterval = setInterval(() => {

    wss.clients.forEach((client) => {

        if (client.isAlive === false) {
            console.log("Klien tidak merespons heartbeat.");
            client.terminate();
            return;
        }

        client.isAlive = false;

        if (client.readyState === WebSocket.OPEN) {
            client.ping();
        }
    });

    console.log("Heartbeat Ping dikirim ke seluruh klien.");

}, HEARTBEAT_INTERVAL);

wss.on("close", () => {
    clearInterval(heartbeatInterval);
});

// SERVER PUSH OTOMATIS SETIAP 5 DETIK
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
console.log("Heartbeat Ping/Pong aktif setiap 15 detik.");
console.log("Room Multiplexing aktif: general, kitchen, management.");
