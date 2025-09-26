import AlertRow from "@/components/AlertRow"
import DashboardHeader from "@/components/DashboardHeader"
import { getAlerts } from "@/lib/api"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"

export default async function Page() {
  const alerts = await getAlerts()

  return (
    <main className="min-h-screen bg-background">
      <div className="max-w-7xl mx-auto p-6 space-y-8">
        <DashboardHeader />

        <Card>
          <CardHeader>
            <CardTitle className="text-xl font-semibold text-foreground flex items-center gap-2">
              Budget Alerts & Actions
              <span className="text-sm font-normal text-muted-foreground">({alerts.length} active)</span>
            </CardTitle>
          </CardHeader>
          <CardContent className="p-0">
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-border bg-muted/50">
                    <th className="p-4 text-left font-semibold text-foreground">Department</th>
                    <th className="p-4 text-left font-semibold text-foreground">Category</th>
                    <th className="p-4 text-left font-semibold text-foreground">Period</th>
                    <th className="p-4 text-left font-semibold text-foreground">Budget Details</th>
                    <th className="p-4 text-left font-semibold text-foreground">Status</th>
                    <th className="p-4 text-left font-semibold text-foreground">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {alerts.map((a: any) => (
                    <AlertRow key={a.id} a={a} />
                  ))}
                </tbody>
              </table>
            </div>
          </CardContent>
        </Card>
      </div>
    </main>
  )
}
