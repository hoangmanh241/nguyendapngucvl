import { useEffect, useState } from 'react'
import { Users, Building2, Briefcase, TrendingUp } from 'lucide-react'
import { reportApi } from '../services/api'

const Dashboard = () => {
  const [stats, setStats] = useState({
    totalEmployees: 0,
    totalDepartments: 0,
    totalContracts: 0,
    totalReviews: 0,
    avgScore: 0,
    expiringContracts: 0,
  })
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await reportApi.getSummary()

        setStats({
          totalEmployees: response.data.totalEmployees,
          totalDepartments: response.data.totalDepartments,
          totalContracts: response.data.totalContracts,
          totalReviews: response.data.totalKpiReviews,
          avgScore: Math.round(response.data.averageKpiScore * 10) / 10,
          expiringContracts: response.data.expiringContracts.length,
        })
      } catch (error) {
        console.error('Error fetching stats:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchStats()
  }, [])

  const statCards = [
    {
      title: 'Tổng nhân viên',
      value: stats.totalEmployees,
      icon: Users,
      color: 'bg-blue-500',
    },
    {
      title: 'Phòng ban',
      value: stats.totalDepartments,
      icon: Building2,
      color: 'bg-green-500',
    },
    {
      title: 'Hợp đồng',
      value: stats.totalContracts,
      icon: Briefcase,
      color: 'bg-purple-500',
    },
    {
      title: 'Điểm TB',
      value: stats.avgScore,
      icon: TrendingUp,
      color: 'bg-orange-500',
    },
  ]

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-gray-500">Đang tải...</div>
      </div>
    )
  }

  return (
    <div>
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Dashboard</h1>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        {statCards.map((stat) => (
          <div key={stat.title} className="card">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600 mb-1">{stat.title}</p>
                <p className="text-3xl font-bold text-gray-900">{stat.value}</p>
              </div>
              <div className={`${stat.color} p-3 rounded-lg`}>
                <stat.icon className="w-6 h-6 text-white" />
              </div>
            </div>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <h2 className="text-xl font-semibold mb-4">Hoạt động gần đây</h2>
          <div className="space-y-3">
            <div className="flex items-center p-3 bg-gray-50 rounded-lg">
              <div className="w-2 h-2 bg-green-500 rounded-full mr-3"></div>
              <p className="text-sm text-gray-700">Hệ thống đang hoạt động bình thường</p>
            </div>
            <div className="flex items-center p-3 bg-gray-50 rounded-lg">
              <div className="w-2 h-2 bg-purple-500 rounded-full mr-3"></div>
              <p className="text-sm text-gray-700">{stats.totalReviews} lượt đánh giá KPI đã ghi nhận</p>
            </div>
          </div>
        </div>

        <div className="card">
          <h2 className="text-xl font-semibold mb-4">Thông báo</h2>
          <div className="space-y-3">
            <div className="flex items-center p-3 bg-blue-50 rounded-lg">
              <div className="w-2 h-2 bg-blue-500 rounded-full mr-3"></div>
              <p className="text-sm text-gray-700">Chào mừng đến với hệ thống HR Management</p>
            </div>
            <div className="flex items-center p-3 bg-yellow-50 rounded-lg">
              <div className="w-2 h-2 bg-yellow-500 rounded-full mr-3"></div>
              <p className="text-sm text-gray-700">
                {stats.expiringContracts} hợp đồng sắp hết hạn trong 30 ngày
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard
