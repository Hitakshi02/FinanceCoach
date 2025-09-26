import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"

export default function DashboardHeader() {
  return (
    <div className="space-y-6">
      {/* Hero Section */}
      <div className="text-center space-y-4 py-8">
        <h1 className="text-4xl font-bold text-foreground text-balance">Agentic Finance Coach</h1>
        <p className="text-lg text-muted-foreground max-w-2xl mx-auto text-pretty">
          Companies bleed millions from mid-quarter overspend. Our agentic finance coach acts today, not next quarter.
        </p>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">Active Alerts</CardTitle>
            <span className="text-destructive text-lg">⚠</span>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-foreground">12</div>
            <p className="text-xs text-muted-foreground">+2 from last week</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">Budget Saved</CardTitle>
            <span className="text-primary text-lg">$</span>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-foreground">$2.4M</div>
            <p className="text-xs text-muted-foreground">+18% from last month</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">Departments</CardTitle>
            <span className="text-primary text-lg">👥</span>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-foreground">8</div>
            <p className="text-xs text-muted-foreground">All monitored</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">Automation Rate</CardTitle>
            <span className="text-primary text-lg">↗</span>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-foreground">94%</div>
            <p className="text-xs text-muted-foreground">+12% from last quarter</p>
          </CardContent>
        </Card>
      </div>

      {/* Process Flow */}
      <Card>
        <CardHeader>
          <CardTitle className="text-lg font-semibold text-foreground">Multi-Agent System Process</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="flex items-center justify-between text-sm">
            <div className="flex items-center space-x-2">
              <div className="w-8 h-8 rounded-full bg-destructive text-destructive-foreground flex items-center justify-center font-semibold">
                1
              </div>
              <span className="font-medium">Analyst detects anomalies</span>
            </div>
            <div className="hidden md:block text-muted-foreground">→</div>
            <div className="flex items-center space-x-2">
              <div className="w-8 h-8 rounded-full bg-primary text-primary-foreground flex items-center justify-center font-semibold">
                2
              </div>
              <span className="font-medium">Planner finds funds</span>
            </div>
            <div className="hidden md:block text-muted-foreground">→</div>
            <div className="flex items-center space-x-2">
              <div className="w-8 h-8 rounded-full bg-secondary text-secondary-foreground flex items-center justify-center font-semibold">
                3
              </div>
              <span className="font-medium">Compliance validates policy</span>
            </div>
            <div className="hidden md:block text-muted-foreground">→</div>
            <div className="flex items-center space-x-2">
              <div className="w-8 h-8 rounded-full bg-accent text-accent-foreground flex items-center justify-center font-semibold">
                4
              </div>
              <span className="font-medium">Action executes</span>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
