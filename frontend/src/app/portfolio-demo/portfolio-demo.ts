import { HttpClient, httpResource } from '@angular/common/http';
import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';

interface PortfolioEntry {
  id: number;
  title: string;
  sort_order: number;
  image_url: string;
}

@Component({
  selector: 'app-portfolio-demo',
  imports: [],
  templateUrl: './portfolio-demo.html',
  styleUrl: './portfolio-demo.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class PortfolioDemo {
  private readonly http = inject(HttpClient);

  protected readonly portfolio = httpResource<PortfolioEntry[]>(() => '/api/portfolio', {
    defaultValue: [],
  });

  protected readonly uploadTitle = signal('');
  protected readonly selectedFile = signal<File | null>(null);

  protected onTitleInput(event: Event): void {
    const el = event.target as HTMLInputElement;
    this.uploadTitle.set(el.value);
  }

  protected onFileSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    const file = input.files?.[0] ?? null;
    this.selectedFile.set(file);
  }

  protected upload(event: Event): void {
    const form = event.target as HTMLFormElement;
    const file = this.selectedFile();
    if (!file) {
      return;
    }
    const fd = new FormData();
    fd.append('file', file);
    fd.append('title', this.uploadTitle().trim());
    this.http.post<PortfolioEntry>('/api/portfolio', fd).subscribe({
      next: () => {
        this.uploadTitle.set('');
        this.selectedFile.set(null);
        form.reset();
        this.portfolio.reload();
      },
    });
  }

  protected remove(id: number): void {
    this.http.delete(`/api/portfolio/${id}`).subscribe({
      next: () => this.portfolio.reload(),
    });
  }
}
