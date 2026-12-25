
import { useEffect, useState } from "react";
import axios from "axios";
import {
  ShoppingCart, IndianRupee, Truck, TrendingUp
} from "lucide-react";

import {
  ResponsiveContainer, BarChart, Bar,
  XAxis, YAxis, Tooltip, CartesianGrid,
  PieChart, Pie, Cell, Legend
} from "recharts";

import "./App.css";

function App() {
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(true);
  const [records, setRecords] = useState([]);
  const [allRecords, setAllRecords] = useState([]);
  const [currentPage, setCurrentPage] = useState(1);
  const [totalRecords, setTotalRecords] = useState(0);
  const [selectedCategory, setSelectedCategory] = useState("All");
  const [selectedStatus, setSelectedStatus] = useState("All");
  const [startDate, setStartDate] = useState("");
  const [endDate, setEndDate] = useState("");
  const [chartMode, setChartMode] = useState("revenue");

  useEffect(() => {
    Promise.all([
      axios.get("http://127.0.0.1:8000/analytics/summary"),
      axios.get("http://127.0.0.1:8000/analytics/records", {
        params: {
          page: currentPage,
          page_size: 10
        }
      }),
      axios.get("http://127.0.0.1:8000/analytics/records/all")
    ])
      .then(([summaryRes, recordsRes, allRecordsRes]) => {
        setData(summaryRes.data);
        setRecords(recordsRes.data.records);
        setTotalRecords(recordsRes.data.total_records);
        setAllRecords(allRecordsRes.data);
      })
      .catch(() => {
        setError("Unable to load dashboard data. Please try again.");
      })
      .finally(() => {
        setIsLoading(false);
      });
  }, [currentPage]);
  

  if (isLoading) {
    return <h2>Loading dashboard data...</h2>;
  }

  if (error) {
    return <h2>{error}</h2>;
  }

  if (!data) {
    return <h2>No dashboard data available.</h2>;
  }



  const categoryData = Object.entries(data.category_revenue).map(
    ([category, revenue]) => ({ category, revenue })
  );

  const deliveryData = data.delivery_performance;

  const filteredCategoryData = categoryData.filter(item =>
    selectedCategory === "All" ||
    item.category === selectedCategory
  );

  const filteredDeliveryData = deliveryData.filter(item =>
    selectedStatus === "All" ||
    item.status === selectedStatus
  );
  const filteredRevenueTrend = data.revenue_trend.filter(item => {
    const date = item.date;

    const afterStart = !startDate || date >= startDate;
    const beforeEnd = !endDate || date <= endDate;

    return afterStart && beforeEnd;
  });
  const filteredRecords = allRecords.filter(item => {
    const afterStart = !startDate || item.order_date >= startDate;
    const beforeEnd = !endDate || item.order_date <= endDate;

    const categoryMatch =
      selectedCategory === "All" ||
      item.category === selectedCategory;

    const statusMatch =
      selectedStatus === "All" ||
      item.status === selectedStatus;

    return afterStart && beforeEnd && categoryMatch && statusMatch;
  });
  const filteredTotalOrders = new Set(
    filteredRecords.map(item => item.order_id)
  ).size;

  const filteredTotalRevenue = filteredRecords.reduce(
    (sum, item) => sum + Number(item.total_value), 0
  );

  const filteredProductsSold = filteredRecords.reduce(
    (sum, item) => sum + Number(item.quantity), 0
  );

  const filteredDelayedOrders = new Set(
    filteredRecords
      .filter(item => item.delivery_delay)
      .map(item => item.order_id)
  ).size;
    const cards = [
    { title: "Total Orders", value: filteredTotalOrders, icon: ShoppingCart },
    { title: "Total Revenue", value: `₹${filteredTotalRevenue.toLocaleString("en-IN")}`, icon: IndianRupee },
    { title: "Delayed Orders", value: filteredDelayedOrders, icon: Truck },
    { title: "Products Sold", value: filteredProductsSold, icon: TrendingUp }
  ];

  const COLORS = ["#2563eb", "#f59e0b"];

  return (
    <div className="dashboard">
      <aside className="sidebar">
        <h2>DataPulse</h2>
        <p className="active">Dashboard</p>
        <p>Analytics</p>
        <p>Orders</p>
        <p>Reports</p>
      </aside>

      <main className="main-content">
        <header>
          <section className="filters">
            <label>
              Start Date:
              <input
                type="date"
                value={startDate}
                onChange={e => setStartDate(e.target.value)}
              />
            </label>

            <label>
              End Date:
              <input
                type="date"
                value={endDate}
                onChange={e => setEndDate(e.target.value)}
              />
            </label>
          <select
            value={selectedCategory}
            onChange={e => setSelectedCategory(e.target.value)}
          >
            <option value="All">All Categories</option>
            {categoryData.map(item => (
              <option key={item.category} value={item.category}>
                {item.category}
              </option>
            ))}
          </select>

          <select
            value={selectedStatus}
            onChange={e => setSelectedStatus(e.target.value)}
          >
            <option value="All">All Delivery Status</option>
            {deliveryData.map(item => (
              <option key={item.status} value={item.status}>
                {item.status}
              </option>
            ))}
          </select>
        </section>
          <div>
            <h1>Analytics Dashboard</h1>
            <p>Live business performance overview</p>
          </div>
          <span className="date">Live Data</span>
        </header>

        <section className="cards">
          {cards.map(card => {
            const Icon = card.icon;
            return (
              <div className="card" key={card.title}>
                <Icon />
                <p>{card.title}</p>
                <h2>{card.value}</h2>
              </div>
            );
          })}
        </section>

        <section className="charts">
          <div className="chart-card">
            <div className="chart-heading">
              <h3>Performance Trend</h3>

              <div className="toggle-buttons">
                <button
                  className={chartMode === "revenue" ? "selected" : ""}
                  onClick={() => setChartMode("revenue")}
                >
                  Revenue
                </button>

                <button
                  className={chartMode === "orders" ? "selected" : ""}
                  onClick={() => setChartMode("orders")}
                >
                  Orders
                </button>
              </div>
            </div>
            <ResponsiveContainer width="100%" height={280}>
              <BarChart data={filteredRevenueTrend}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" />
                <YAxis />
                <Tooltip />
                <Bar
                    dataKey={chartMode === "revenue" ? "revenue" : "orders"}
                    fill="#2563eb"
                  />
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="chart-card">
            <h3>Category Revenue</h3>
            <ResponsiveContainer width="100%" height={280}>
              <BarChart data={filteredCategoryData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="category" />
                <YAxis
                  tickFormatter={(value) =>
                    chartMode === "revenue" ? `₹${value}` : value
                  }
                />
                <Tooltip />
                <Bar dataKey="revenue" fill="#7c3aed" />
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="chart-card">
            <h3>Delivery Performance</h3>
            <ResponsiveContainer width="100%" height={280}>
              <PieChart>
                <Pie
                  data={filteredDeliveryData}
                  dataKey="orders"
                  nameKey="status"
                  cx="50%"
                  cy="50%"
                  outerRadius={90}
                  label
                >
                  {deliveryData.map((entry, index) => (
                    <Cell
                      key={entry.status}
                      fill={COLORS[index % COLORS.length]}
                    />
                  ))}
                </Pie>
                <Tooltip />
                <Legend />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </section>
        <section className="orders-section">
          <h2>Orders Details</h2>
          <p>Detailed view of customer orders</p>

          <div className="table-container">
            <table>
              <thead>
                <tr>
                  <th>Order ID</th>
                  <th>Order Date</th>
                  <th>Category</th>
                  <th>Quantity</th>
                  <th>Revenue</th>
                  <th>Delivery Status</th>
                </tr>
              </thead>

              <tbody>
                {records
                  .filter(item => {
                    const afterStart = !startDate || item.order_date >= startDate;
                    const beforeEnd = !endDate || item.order_date <= endDate;
                    const categoryMatch =
                      selectedCategory === "All" || item.category === selectedCategory;
                    const statusMatch =
                      selectedStatus === "All" || item.status === selectedStatus;

                    return afterStart && beforeEnd && categoryMatch && statusMatch;
                  })
                  .map((item, index) => (
                  <tr key={`${item.order_id}-${item.product_id}-${index}`}>
                    <td>{item.order_id}</td>
                    <td>{item.order_date}</td>
                    <td>{item.category}</td>
                    <td>{item.quantity}</td>
                    <td>₹{Number(item.total_value).toLocaleString("en-IN")}</td>
                    <td>{item.status}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <div className="pagination">
            <button
              onClick={() => setCurrentPage(currentPage - 1)}
              disabled={currentPage === 1}
            >
              Previous
            </button>

            <span>
              Page {currentPage} of {Math.max(1, Math.ceil(totalRecords / 10))}
            </span>

            <button
              onClick={() => setCurrentPage(currentPage + 1)}
              disabled={currentPage * 10 >= totalRecords}
            >
              Next
            </button>
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;
