import { HttpClient, httpResource } from '@angular/common/http';
import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';

interface ItemRow {
  id: number;
  title: string;
  created_at: string;
}

@Component({
  selector: 'app-items-demo',
  imports: [],
  templateUrl: './items-demo.html',
  styleUrl: './items-demo.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class ItemsDemo {
  private readonly http = inject(HttpClient);

  protected readonly items = httpResource<ItemRow[]>(() => '/api/items', {
    defaultValue: [],
  });

  protected readonly draftTitle = signal('');

  protected onDraftInput(event: Event): void {
    const el = event.target as HTMLInputElement;
    this.draftTitle.set(el.value);
  }

  protected addItem(): void {
    const title = this.draftTitle().trim();
    if (!title) {
      return;
    }
    this.http.post<ItemRow>('/api/items', { title }).subscribe({
      next: () => {
        this.draftTitle.set('');
        this.items.reload();
      },
    });
  }

  protected removeItem(id: number): void {
    this.http.delete(`/api/items/${id}`).subscribe({
      next: () => this.items.reload(),
    });
  }
}
