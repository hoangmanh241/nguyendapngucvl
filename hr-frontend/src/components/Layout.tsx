import { Link, useLocation } from 'react-router-dom'
import {
  Home,
  Users,
  Building2,
  BarChart3,
  Menu,
  X,
  LogOut,
  ChevronDown,
  Bell,
  FileText,
  History,
  Sparkles,
  Briefcase,
  ClipboardList,
} from 'lucide-react'
import { useState } from 'react'
import { useAuth } from '../contexts/AuthContext'

interface LayoutProps {
  children: React.ReactNode
}

const Layout = ({ children }: LayoutProps) => {
  const location = useLocation()
  const { user, logout } = useAuth()
  const [sidebarOpen, setSidebarOpen] = useState(false)
  const [profileOpen, setProfileOpen] = useState(false)

  const navigation = [
    { name: 'Trang chủ', href: '/', icon: Home, roles: ['Employee', 'Manager', 'Admin'] },
    { name: 'Nhân viên', href: '/employees', icon: Users, roles: ['Employee', 'Manager', 'Admin'] },
    { name: 'Phòng ban', href: '/departments', icon: Building2, roles: ['Manager', 'Admin'] },
    { name: 'Chức vụ', href: '/positions', icon: Briefcase, roles: ['Manager', 'Admin'] },
    { name: 'Hợp đồng', href: '/contracts', icon: FileText, roles: ['Manager', 'Admin'] },
    { name: 'Quá trình', href: '/work-histories', icon: History, roles: ['Manager', 'Admin'] },
    { name: 'Đánh giá KPI', href: '/kpi', icon: BarChart3, roles: ['Employee', 'Manager', 'Admin'] },
    { name: 'AI đánh giá', href: '/ai-evaluation', icon: Sparkles, roles: ['Manager', 'Admin'] },
    { name: 'Báo cáo', href: '/reports', icon: ClipboardList, roles: ['Manager', 'Admin'] },
  ]

  const filteredNavigation = navigation.filter((item) =>
    item.roles.includes(user?.role || 'Employee')
  )

  const getRoleBadge = (role: string) => {
    const badges = {
      Admin: 'bg-red-100 text-red-700',
      Manager: 'bg-purple-100 text-purple-700',
      Employee: 'bg-blue-100 text-blue-700',
    }
    return badges[role as keyof typeof badges] || badges.Employee
  }

  const getRoleText = (role: string) => {
    const texts = {
      Admin: 'Quản trị viên',
      Manager: 'Quản lý',
      Employee: 'Nhân viên',
    }
    return texts[role as keyof typeof texts] || 'Nhân viên'
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      {/* Mobile sidebar backdrop */}
      {sidebarOpen && (
        <div
          className="fixed inset-0 bg-black bg-opacity-50 z-20 lg:hidden backdrop-blur-sm"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      {/* Sidebar */}
      <aside
        className={`fixed inset-y-0 left-0 z-30 w-72 bg-white shadow-2xl transform transition-transform duration-300 ease-in-out lg:translate-x-0 ${
          sidebarOpen ? 'translate-x-0' : '-translate-x-full'
        }`}
      >
        <div className="flex items-center justify-between h-20 px-6 border-b border-gray-200 bg-gradient-to-r from-blue-600 to-purple-600">
          <div className="flex items-center">
            <div className="w-10 h-10 bg-white rounded-xl flex items-center justify-center mr-3 shadow-lg">
              <Building2 className="w-6 h-6 text-blue-600" />
            </div>
            <div>
              <h1 className="text-lg font-bold text-white">HR System</h1>
              <p className="text-xs text-blue-100">Management Portal</p>
            </div>
          </div>
          <button
            onClick={() => setSidebarOpen(false)}
            className="lg:hidden text-white hover:bg-white/20 p-2 rounded-lg transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* User Info */}
        <div className="p-4 border-b border-gray-200 bg-gradient-to-br from-gray-50 to-white">
          <div className="flex items-center">
            <div className="w-12 h-12 bg-gradient-to-br from-blue-500 to-purple-500 rounded-xl flex items-center justify-center text-white font-bold text-lg shadow-lg">
              {user?.employee?.fullName?.charAt(0) || user?.username?.charAt(0).toUpperCase()}
            </div>
            <div className="ml-3 flex-1">
              <p className="font-semibold text-gray-900 text-sm">
                {user?.employee?.fullName || user?.username}
              </p>
              <span
                className={`inline-block px-2 py-0.5 rounded-full text-xs font-medium mt-1 ${getRoleBadge(
                  user?.role || 'Employee'
                )}`}
              >
                {getRoleText(user?.role || 'Employee')}
              </span>
            </div>
          </div>
        </div>

        <nav className="mt-4 px-3 space-y-1">
          {filteredNavigation.map((item) => {
            const isActive = location.pathname === item.href
            return (
              <Link
                key={item.name}
                to={item.href}
                onClick={() => setSidebarOpen(false)}
                className={`flex items-center px-4 py-3 rounded-xl transition-all duration-200 ${
                  isActive
                    ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-lg shadow-blue-200'
                    : 'text-gray-700 hover:bg-gray-100'
                }`}
              >
                <item.icon className="w-5 h-5 mr-3" />
                <span className="font-medium">{item.name}</span>
              </Link>
            )
          })}
        </nav>

        {/* Logout Button */}
        <div className="absolute bottom-0 left-0 right-0 p-4 border-t border-gray-200 bg-white">
          <button
            onClick={logout}
            className="w-full flex items-center justify-center px-4 py-3 text-red-600 hover:bg-red-50 rounded-xl transition-colors font-medium"
          >
            <LogOut className="w-5 h-5 mr-2" />
            Đăng xuất
          </button>
        </div>
      </aside>

      {/* Main content */}
      <div className="lg:pl-72">
        {/* Top bar */}
        <header className="bg-white shadow-sm border-b border-gray-200 sticky top-0 z-10 backdrop-blur-lg bg-white/95">
          <div className="flex items-center justify-between h-16 px-6">
            <button
              onClick={() => setSidebarOpen(true)}
              className="lg:hidden text-gray-500 hover:text-gray-700 hover:bg-gray-100 p-2 rounded-lg transition-colors"
            >
              <Menu className="w-6 h-6" />
            </button>

            <div className="flex-1 lg:block hidden">
              <h2 className="text-lg font-semibold text-gray-800">
                {navigation.find((item) => item.href === location.pathname)?.name || 'Dashboard'}
              </h2>
            </div>

            <div className="flex items-center space-x-3">
              {/* Notifications */}
              <button className="relative p-2 text-gray-500 hover:text-gray-700 hover:bg-gray-100 rounded-lg transition-colors">
                <Bell className="w-5 h-5" />
                <span className="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full"></span>
              </button>

              {/* Profile Dropdown */}
              <div className="relative">
                <button
                  onClick={() => setProfileOpen(!profileOpen)}
                  className="flex items-center space-x-2 px-3 py-2 hover:bg-gray-100 rounded-lg transition-colors"
                >
                  <div className="w-8 h-8 bg-gradient-to-br from-blue-500 to-purple-500 rounded-lg flex items-center justify-center text-white font-semibold text-sm">
                    {user?.employee?.fullName?.charAt(0) || user?.username?.charAt(0).toUpperCase()}
                  </div>
                  <span className="text-sm font-medium text-gray-700 hidden md:block">
                    {user?.employee?.fullName || user?.username}
                  </span>
                  <ChevronDown className="w-4 h-4 text-gray-500" />
                </button>

                {profileOpen && (
                  <div className="absolute right-0 mt-2 w-56 bg-white rounded-xl shadow-xl border border-gray-200 py-2 z-50">
                    <div className="px-4 py-3 border-b border-gray-200">
                      <p className="text-sm font-medium text-gray-900">
                        {user?.employee?.fullName || user?.username}
                      </p>
                      <p className="text-xs text-gray-500 mt-1">{user?.employee?.email}</p>
                    </div>
                    <button
                      onClick={logout}
                      className="w-full flex items-center px-4 py-2 text-sm text-red-600 hover:bg-red-50 transition-colors"
                    >
                      <LogOut className="w-4 h-4 mr-2" />
                      Đăng xuất
                    </button>
                  </div>
                )}
              </div>
            </div>
          </div>
        </header>

        {/* Page content */}
        <main className="p-6">{children}</main>
      </div>
    </div>
  )
}

export default Layout
