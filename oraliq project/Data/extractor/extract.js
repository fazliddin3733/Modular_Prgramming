
const fs = require("fs");

// JSON faylni o'qish
const path = require("path");

const json = fs.readFileSync(
    path.join(__dirname, "products.json"),
    "utf8"
);
const data = JSON.parse(json);

// Ma'lumotlar ro'yxati
const products = Array.isArray(data)
    ? data
    : data.products || data.data || data.results;

// Ma'lumotlarni tekshirish
if (!Array.isArray(products) || products.length === 0) {
    throw new Error("Products ma'lumotlari topilmadi!");
}

// CSV ustunlari
const columns = Object.keys(products[0]);

// CSV yaratish
const csv = [
    columns.join(","),

    ...products.map(product =>
        columns.map(column => {
            let value = product[column] ?? "";

            if (typeof value === "object") {
                value = JSON.stringify(value);
            }

            return `"${String(value).replace(/"/g, '""')}"`;
        }).join(",")
    )
].join("\n");

// CSV faylga yozish
fs.writeFileSync("products.csv", "\uFEFF" + csv);

console.log("CSV muvaffaqiyatli yaratildi!");
