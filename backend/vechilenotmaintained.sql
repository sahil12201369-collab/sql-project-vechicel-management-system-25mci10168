SELECT 
    V.registration_number,
    MAX(M.date) AS Last_Service_Date
FROM Maintenance M
JOIN Vehicles V ON M.vehicle_id = V.vehicle_id
GROUP BY V.registration_number
HAVING MAX(M.date) < '2025-10-01';
